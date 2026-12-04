"""PCVRHyFormer: A hybrid transformer model for post-click conversion rate prediction."""

import logging
import math
import torch
import torch.nn as nn
import torch.nn.functional as F
from typing import Any, Dict, List, NamedTuple, Tuple, Optional, Union

from dataset import TS_FLOAT_DIM, TS_STAT_DIM


class ModelInput(NamedTuple):
    user_int_feats: torch.Tensor
    item_int_feats: torch.Tensor
    user_dense_feats: torch.Tensor
    item_dense_feats: torch.Tensor
    seq_data: dict        # {domain: tensor [B, S, L]}
    seq_lens: dict        # {domain: tensor [B]}
    seq_time_buckets: dict  # {domain: tensor [B, L]}
    req_hod: Optional[torch.Tensor] = None
    req_dow: Optional[torch.Tensor] = None
    req_weekend: Optional[torch.Tensor] = None
    aligned_pair_int_feats: Optional[torch.Tensor] = None
    aligned_pair_dense_feats: Optional[torch.Tensor] = None
    aligned_pair_dense_missing_mask: Optional[torch.Tensor] = None
    user_dense_missing_mask: Optional[torch.Tensor] = None
    # DualQ time features (optional, zero-filled when absent)
    seq_ts_stat_feats: Optional[dict] = None   # {domain: (B, TS_STAT_DIM)}
    seq_ts_float_feats: Optional[dict] = None  # {domain: (B, TS_FLOAT_DIM, L)}
    seq_gap_buckets: Optional[dict] = None     # {domain: (B, L)}
    global_time_feats: Optional[torch.Tensor] = None  # (B, 3)
    # Item OOF dense features (optional)
    item_oof_dense_feats: Optional[torch.Tensor] = None  # (B, oof_dim)


FEATURE_SEMANTICS_LEGACY = 1
FEATURE_SEMANTICS_DISTINCT = 2


def _validate_feature_semantics_version(version: int) -> int:
    version = int(version)
    if version not in (FEATURE_SEMANTICS_LEGACY, FEATURE_SEMANTICS_DISTINCT):
        raise ValueError(
            "feature_semantics_version must be 1 (legacy) or 2 "
            "(distinct padding/raw-zero/missing)"
        )
    return version


def _feature_semantics_label(version: int) -> str:
    version = _validate_feature_semantics_version(version)
    if version == FEATURE_SEMANTICS_LEGACY:
        return "feature_semantics_version=1 (legacy)"
    return "feature_semantics_version=2 (distinct padding/raw-zero/missing)"


class QRHashEmbed(nn.Module):
    """Quotient-remainder embedding for high-cardinality ids."""

    def __init__(
        self,
        num_embeddings: int,
        emb_dim: int,
        bucket_size: int,
        padding_idx: int = 0,
    ) -> None:
        super().__init__()
        if padding_idx != 0:
            raise ValueError("QRHashEmbed only supports padding_idx=0")
        self.num_embeddings = int(num_embeddings)
        self.emb_dim = int(emb_dim)
        self.bucket_size = int(bucket_size)
        self.padding_idx = int(padding_idx)
        num_ids = self.num_embeddings - 1
        self.num_quotient_buckets = math.ceil(num_ids / self.bucket_size)
        self.remainder_emb = nn.Embedding(self.bucket_size + 1, emb_dim, padding_idx=0)
        self.quotient_emb = nn.Embedding(self.num_quotient_buckets + 1, emb_dim, padding_idx=0)
        self.reset_parameters()

    def reset_parameters(self) -> None:
        nn.init.xavier_normal_(self.remainder_emb.weight.data)
        nn.init.xavier_normal_(self.quotient_emb.weight.data)
        self.remainder_emb.weight.data[0, :] = 0
        self.quotient_emb.weight.data[0, :] = 0

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x.long()
        valid = x > 0
        shifted = torch.clamp(x - 1, min=0)
        quotient = torch.div(shifted, self.bucket_size, rounding_mode='floor') + 1
        remainder = torch.remainder(shifted, self.bucket_size) + 1
        zeros = torch.zeros_like(x)
        quotient = torch.where(valid, quotient, zeros)
        remainder = torch.where(valid, remainder, zeros)
        return self.remainder_emb(remainder) * self.quotient_emb(quotient)


class DeepFeatureInteraction(nn.Module):
    """Multi-layer feature interaction via expansion + Hadamard product."""

    def __init__(
        self,
        d_model: int,
        expansion_factor: int = 4,
        num_layers: int = 2,
        dropout_rate: float = 0.0,
        gate_init: float = -3.0,
    ) -> None:
        super().__init__()
        self.num_layers = num_layers
        self.expansion_factor = expansion_factor
        self.layers = nn.ModuleList([
            nn.Sequential(
                nn.Linear(d_model, d_model * expansion_factor, bias=False),
                nn.ReLU(),
                nn.Dropout(dropout_rate),
            )
            for _ in range(num_layers)
        ])
        self.layer_gates = nn.Parameter(torch.full((num_layers,), gate_init))

    def forward(self, X: torch.Tensor) -> torch.Tensor:
        B, S, D = X.shape
        for i in range(self.num_layers):
            H = self.layers[i](X).view(B, S, self.expansion_factor, D)
            interaction = torch.einsum("bsd,bsrd->bsd", X, H)
            alpha = torch.sigmoid(self.layer_gates[i])
            X = X + alpha * interaction
        return X


def _build_sparse_emb(
    vocab_size: int,
    emb_dim: int,
    emb_skip_threshold: int,
    feature_semantics_version: int = FEATURE_SEMANTICS_LEGACY,
) -> Optional[nn.Module]:
    """Build a sparse feature embedding.

    Version 1 reserves 0 for padding and V+1 for the merged raw-zero/missing
    bucket. Version 2 additionally reserves V+1 for raw zero and V+2 for
    missing/invalid. High-cardinality features use QRHashEmbed.
    """
    if int(vocab_size) <= 0:
        return None
    version = _validate_feature_semantics_version(feature_semantics_version)
    num_embeddings = int(vocab_size) + (2 if version == FEATURE_SEMANTICS_LEGACY else 3)
    if emb_skip_threshold > 0 and int(vocab_size) > emb_skip_threshold:
        return QRHashEmbed(num_embeddings, emb_dim, emb_skip_threshold, padding_idx=0)
    return nn.Embedding(num_embeddings, emb_dim, padding_idx=0)


def _new_feature_embedding(
    vocab_size: int,
    emb_dim: int,
    emb_skip_threshold: int,
    feature_semantics_version: int = FEATURE_SEMANTICS_LEGACY,
) -> Optional[nn.Module]:
    return _build_sparse_emb(
        vocab_size, emb_dim, emb_skip_threshold, feature_semantics_version
    )


def _xavier_init_embedding_weight(weight: torch.Tensor) -> None:
    with torch.no_grad():
        nn.init.xavier_normal_(weight)
        if weight.shape[0] > 0:
            weight[0].zero_()


def _xavier_init_sparse_embedding_module(module: nn.Module) -> "set[int]":
    if isinstance(module, QRHashEmbed):
        _xavier_init_embedding_weight(module.remainder_emb.weight)
        _xavier_init_embedding_weight(module.quotient_emb.weight)
        return {
            module.remainder_emb.weight.data_ptr(),
            module.quotient_emb.weight.data_ptr(),
        }
    if isinstance(module, nn.Embedding):
        _xavier_init_embedding_weight(module.weight)
        return {module.weight.data_ptr()}
    raise TypeError(f"Unsupported sparse module type: {type(module).__name__}")


def _reinit_embedding_weight(
    weight: torch.Tensor,
    mode: str,
    noise_std: float,
    keep_ratio: float,
) -> bool:
    mode = str(mode)
    if mode == "none":
        return False
    if noise_std < 0:
        raise ValueError("noise_std must be >= 0")
    if not 0.0 <= keep_ratio <= 1.0:
        raise ValueError("keep_ratio must be between 0 and 1")

    with torch.no_grad():
        if mode == "xavier":
            nn.init.xavier_normal_(weight)
            if weight.shape[0] > 0:
                weight[0].zero_()
            if not torch.isfinite(weight).all():
                raise RuntimeError("Sparse reinit produced NaN or Inf")
            return True

        if mode not in ("center_noise", "center_blend"):
            raise ValueError(f"Unsupported sparse reinit mode: {mode!r}")

        if weight.shape[0] <= 1:
            weight.zero_()
            return True

        valid = weight[1:]
        old = valid.clone()
        center = old.mean(dim=0, keepdim=True)
        noise = torch.randn_like(old) * float(noise_std)
        if mode == "center_noise":
            valid.copy_(center + noise)
        else:
            valid.copy_(float(keep_ratio) * old + (1.0 - float(keep_ratio)) * center + noise)
        weight[0].zero_()
        if not torch.isfinite(weight).all():
            raise RuntimeError("Sparse reinit produced NaN or Inf")
        return True


def _reinit_sparse_embedding_module(
    module: nn.Module,
    mode: str,
    noise_std: float,
    keep_ratio: float,
) -> "set[int]":
    if mode == "none":
        return set()
    if isinstance(module, QRHashEmbed):
        ptrs = set()
        if _reinit_embedding_weight(module.remainder_emb.weight, mode, noise_std, keep_ratio):
            ptrs.add(module.remainder_emb.weight.data_ptr())
        if _reinit_embedding_weight(module.quotient_emb.weight, mode, noise_std, keep_ratio):
            ptrs.add(module.quotient_emb.weight.data_ptr())
        return ptrs
    if isinstance(module, nn.Embedding):
        if _reinit_embedding_weight(module.weight, mode, noise_std, keep_ratio):
            return {module.weight.data_ptr()}
        return set()
    raise TypeError(f"Unsupported sparse module type: {type(module).__name__}")


def _parse_feat_ids(value: Optional[Union[str, List[int]]]) -> List[int]:
    if value is None:
        return []
    parts = value.split(',') if isinstance(value, str) else list(value)
    out = []
    seen = set()
    for part in parts:
        if isinstance(part, str):
            part = part.strip()
            if not part or part.lower() == 'none':
                continue
        fid = int(part)
        if fid not in seen:
            out.append(fid)
            seen.add(fid)
    return out


def _parse_dense_token_groups(
    value: Optional[Union[str, List[List[int]]]],
) -> List[List[int]]:
    if value is None:
        return []
    if isinstance(value, str):
        text = value.strip()
        if not text or text.lower() == 'none':
            return []
        raw_groups = text.split('|')
    else:
        raw_groups = list(value)

    groups: List[List[int]] = []
    for raw_group in raw_groups:
        if isinstance(raw_group, str):
            parts = [part.strip() for part in raw_group.split(',') if part.strip()]
            if not parts:
                raise ValueError("Dense token group cannot be empty")
            group = [int(part) for part in parts]
        else:
            group = [int(fid) for fid in raw_group]
            if not group:
                raise ValueError("Dense token group cannot be empty")
        groups.append(group)
    return groups


def _build_proj(in_dim: int, d_model: int) -> nn.Sequential:
    return nn.Sequential(nn.Linear(in_dim, d_model), nn.LayerNorm(d_model), nn.SiLU())


# ═══════════════════════════════════════════════════════════════════════════════
# Rotary Position Embedding (RoPE)
# ═══════════════════════════════════════════════════════════════════════════════


class RotaryEmbedding(nn.Module):
    """Precomputes and caches RoPE cos/sin values.

    Attributes:
        dim: Rotary embedding dimension.
        max_seq_len: Maximum sequence length for cache.
        base: Base frequency for rotary encoding.
    """

    def __init__(self, dim: int, max_seq_len: int = 2048, base: float = 10000.0) -> None:
        super().__init__()
        self.dim = dim
        self.max_seq_len = max_seq_len
        self.base = base

        # Precompute inv_freq: (dim // 2,)
        inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2).float() / dim))
        self.register_buffer('inv_freq', inv_freq, persistent=False)

        # Precompute cache
        self._build_cache(max_seq_len)

    def _build_cache(self, seq_len: int) -> None:
        t = torch.arange(seq_len, dtype=self.inv_freq.dtype, device=self.inv_freq.device)
        freqs = torch.outer(t, self.inv_freq)  # (seq_len, dim // 2)
        emb = torch.cat([freqs, freqs], dim=-1)  # (seq_len, dim)
        self.register_buffer('cos_cached', emb.cos().unsqueeze(0), persistent=False)  # (1, seq_len, dim)
        self.register_buffer('sin_cached', emb.sin().unsqueeze(0), persistent=False)  # (1, seq_len, dim)

    def forward(self, seq_len: int, device: torch.device) -> Tuple[torch.Tensor, torch.Tensor]:
        """Computes cos/sin values for the given sequence length.

        Returns pre-computed slices from the cache. The cache is built once
        in __init__ with max_seq_len; no runtime expansion is performed so
        that the forward pass remains compatible with torch.compile().
        """
        cos = self.cos_cached[:, :seq_len, :].to(device)
        sin = self.sin_cached[:, :seq_len, :].to(device)
        return cos, sin


def rotate_half(x: torch.Tensor) -> torch.Tensor:
    """Swaps and negates the first and second halves of the last dimension."""
    x1 = x[..., : x.shape[-1] // 2]
    x2 = x[..., x.shape[-1] // 2 :]
    return torch.cat([-x2, x1], dim=-1)


def apply_rope_to_tensor(
    x: torch.Tensor,
    cos: torch.Tensor,
    sin: torch.Tensor,
) -> torch.Tensor:
    """Applies Rotary Position Embedding to a single tensor.

    Args:
        x: (B, num_heads, L, head_dim)
        cos: (1, L_max, head_dim) or (B, L, head_dim) for batch-specific positions.
        sin: Same shape as cos.

    Returns:
        Rotated tensor of shape (B, num_heads, L, head_dim).
    """
    L = x.shape[2]
    cos_ = cos[:, :L, :].unsqueeze(1)  # (*, 1, L, head_dim)
    sin_ = sin[:, :L, :].unsqueeze(1)
    return x * cos_ + rotate_half(x) * sin_


# ═══════════════════════════════════════════════════════════════════════════════
# HyFormer Basic Components
# ═══════════════════════════════════════════════════════════════════════════════


class SwiGLU(nn.Module):
    """SwiGLU activation: x1 * SiLU(x2)."""

    def __init__(self, d_model: int, hidden_mult: int = 4) -> None:
        super().__init__()
        hidden_dim = d_model * hidden_mult
        self.fc = nn.Linear(d_model, 2 * hidden_dim)
        self.fc_out = nn.Linear(hidden_dim, d_model)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.fc(x)
        x1, x2 = x.chunk(2, dim=-1)
        x = x1 * F.silu(x2)
        x = self.fc_out(x)
        return x


class RoPEMultiheadAttention(nn.Module):
    """Multi-head attention with Rotary Position Embedding support.

    Manually projects Q/K/V and reshapes for multi-head, then injects RoPE
    after projection and before dot-product. Uses F.scaled_dot_product_attention
    for efficient computation.
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        dropout: float = 0.0,
        rope_on_q: bool = True,
    ) -> None:
        super().__init__()
        self.d_model = d_model
        self.num_heads = num_heads
        self.head_dim = d_model // num_heads
        self.rope_on_q = rope_on_q
        self.dropout = dropout

        assert d_model % num_heads == 0, "d_model must be divisible by num_heads"

        self.W_q = nn.Linear(d_model, d_model)
        self.W_k = nn.Linear(d_model, d_model)
        self.W_v = nn.Linear(d_model, d_model)
        self.W_o = nn.Linear(d_model, d_model)
        self.W_g = nn.Linear(d_model, d_model)

        nn.init.zeros_(self.W_g.weight)
        nn.init.constant_(self.W_g.bias, 1.0)

    def forward(
        self,
        query: torch.Tensor,
        key: torch.Tensor,
        value: torch.Tensor,
        key_padding_mask: Optional[torch.Tensor] = None,
        attn_mask: Optional[torch.Tensor] = None,
        rope_cos: Optional[torch.Tensor] = None,
        rope_sin: Optional[torch.Tensor] = None,
        q_rope_cos: Optional[torch.Tensor] = None,
        q_rope_sin: Optional[torch.Tensor] = None,
        need_weights: bool = False,
    ) -> tuple:
        """Computes multi-head attention with optional RoPE.

        Args:
            query: (B, Lq, D)
            key: (B, Lk, D)
            value: (B, Lk, D)
            key_padding_mask: (B, Lk), True indicates padding positions.
            attn_mask: (Lq, Lk) or (B*num_heads, Lq, Lk), additive mask.
            rope_cos: (1, L, head_dim), RoPE for KV side (also used for Q
                unless q_rope_* is provided).
            rope_sin: Same shape as rope_cos.
            q_rope_cos: (B, Lq, head_dim) or (1, Lq, head_dim), Q-specific
                RoPE for cross-attention with gathered positions.
            q_rope_sin: Same shape as q_rope_cos.
            need_weights: Compatibility parameter, not used.

        Returns:
            Tuple of (output, None).
        """
        B, Lq, _ = query.shape
        Lk = key.shape[1]

        # 1. Linear projection
        Q = self.W_q(query)  # (B, Lq, D)
        K = self.W_k(key)    # (B, Lk, D)
        V = self.W_v(value)  # (B, Lk, D)

        # 2. Reshape to (B, num_heads, L, head_dim)
        Q = Q.view(B, Lq, self.num_heads, self.head_dim).transpose(1, 2)
        K = K.view(B, Lk, self.num_heads, self.head_dim).transpose(1, 2)
        V = V.view(B, Lk, self.num_heads, self.head_dim).transpose(1, 2)

        # 3. Apply RoPE independently to Q and K
        if rope_cos is not None and rope_sin is not None:
            # K always uses rope_cos/rope_sin (KV-side positional encoding)
            K = apply_rope_to_tensor(K, rope_cos, rope_sin)

            if self.rope_on_q:
                # Q side: prefer dedicated q_rope_cos/sin (top_k positions in LongerEncoder cross-attn)
                q_cos = q_rope_cos if q_rope_cos is not None else rope_cos
                q_sin = q_rope_sin if q_rope_sin is not None else rope_sin
                Q = apply_rope_to_tensor(Q, q_cos, q_sin)

        # 4. Convert key_padding_mask to SDPA format
        sdpa_attn_mask = None
        if key_padding_mask is not None:
            # key_padding_mask: (B, Lk), True = padding
            # SDPA expects (B, 1, 1, Lk) bool mask, True = attend
            sdpa_attn_mask = ~key_padding_mask.unsqueeze(1).unsqueeze(2)  # (B, 1, 1, Lk)
            sdpa_attn_mask = sdpa_attn_mask.expand(B, self.num_heads, Lq, Lk)

        if attn_mask is not None:
            # attn_mask: additive float mask (Lq, Lk), -inf means do not attend
            # Convert to bool: positions that are not -inf are True
            bool_attn = (attn_mask == 0)  # (Lq, Lk)
            bool_attn = bool_attn.unsqueeze(0).unsqueeze(0).expand(B, self.num_heads, Lq, Lk)
            if sdpa_attn_mask is not None:
                sdpa_attn_mask = sdpa_attn_mask & bool_attn
            else:
                sdpa_attn_mask = bool_attn

        # 5. Scaled Dot-Product Attention
        dropout_p = self.dropout if self.training else 0.0
        out = F.scaled_dot_product_attention(
            Q, K, V,
            attn_mask=sdpa_attn_mask,
            dropout_p=dropout_p,
        )  # (B, num_heads, Lq, head_dim)

        # Replace NaN from all-padding softmax with 0 (zero vectors preserve original input via residual)
        out = torch.nan_to_num(out, nan=0.0)

        # 6. Reshape back and output projection
        out = out.transpose(1, 2).contiguous().view(B, Lq, self.d_model)
        G = self.W_g(query)
        out = out * torch.sigmoid(G)
        out = self.W_o(out)

        return out, None


class CrossAttention(nn.Module):
    """Cross-attention module.

    Query comes from global tokens (Q tokens), Key/Value comes from sequence
    tokens. Only applies RoPE to KV side (rope_on_q=False).
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        dropout: float = 0.0,
        ln_mode: str = 'pre'
    ) -> None:
        super().__init__()
        self.ln_mode = ln_mode

        self.attn = RoPEMultiheadAttention(
            d_model=d_model,
            num_heads=num_heads,
            dropout=dropout,
            rope_on_q=False,
        )

        if ln_mode in ['pre', 'post']:
            self.norm_q = nn.LayerNorm(d_model)
            self.norm_kv = nn.LayerNorm(d_model)

    def forward(
        self,
        query: torch.Tensor,
        key_value: torch.Tensor,
        key_padding_mask: Optional[torch.Tensor] = None,
        rope_cos: Optional[torch.Tensor] = None,
        rope_sin: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """Computes cross-attention between query tokens and sequence tokens.

        Args:
            query: (B, Nq, D), query tokens.
            key_value: (B, L, D), sequence tokens.
            key_padding_mask: (B, L), True indicates padding positions.
            rope_cos: (1, L, head_dim), KV-side RoPE cosine values.
            rope_sin: (1, L, head_dim), KV-side RoPE sine values.

        Returns:
            Output tensor of shape (B, Nq, D).
        """
        residual = query

        if self.ln_mode == 'pre':
            query = self.norm_q(query)
            key_value = self.norm_kv(key_value)

        out, _ = self.attn(
            query=query,
            key=key_value,
            value=key_value,
            key_padding_mask=key_padding_mask,
            rope_cos=rope_cos,
            rope_sin=rope_sin,
        )

        out = residual + out

        if self.ln_mode == 'post':
            out = self.norm_q(out)

        return out


class RankMixerBlock(nn.Module):
    """HyFormer Query Boosting block.

    Performs three steps:
    1. Token Mixing: Parameter-free tensor reshaping.
    2. FFN: shared across tokens or independent per token position.
    3. Residual connection: Q_boost = Q + Q_e.

    Constraint: d_model must be divisible by n_total in 'full' mode.
    """

    def __init__(
        self,
        d_model: int,
        n_total: int,  # T = Nq + Nns
        hidden_mult: int = 4,
        dropout: float = 0.0,
        mode: str = 'full',  # 'full' | 'ffn_only' | 'none'
        ffn_type: str = 'shared',  # 'shared' | 'per_token'
    ) -> None:
        super().__init__()
        self.T = n_total
        self.D = d_model
        self.mode = mode
        self.ffn_type = str(ffn_type).lower()
        if self.ffn_type not in {'shared', 'per_token'}:
            raise ValueError("rank_mixer_ffn_type must be 'shared' or 'per_token'")

        if mode == 'none':
            # Pure identity mapping, no submodules created
            return

        if mode == 'full':
            if d_model % n_total != 0:
                raise ValueError(
                    f"d_model={d_model} must be divisible by T={n_total} for token mixing."
                )
            self.d_sub = d_model // n_total

        # Both FFN parameterizations are used by full and ffn_only modes.
        hidden_dim = d_model * hidden_mult
        if self.ffn_type == 'per_token':
            # Preserve the original PerFFN experiment: each token has its own
            # LayerNorm, two Linear layers, and two Dropout sites.
            self.token_ffns = nn.ModuleList([
                nn.Sequential(
                    nn.LayerNorm(d_model),
                    nn.Linear(d_model, hidden_dim),
                    nn.GELU(),
                    nn.Dropout(dropout),
                    nn.Linear(hidden_dim, d_model),
                    nn.Dropout(dropout),
                )
                for _ in range(n_total)
            ])
        else:
            self.norm = nn.LayerNorm(d_model)
            self.fc1 = nn.Linear(d_model, hidden_dim)
            self.fc2 = nn.Linear(hidden_dim, d_model)
            self.dropout = nn.Dropout(dropout)
        # Post-LN after residual to stabilize stacked block outputs
        self.post_norm = nn.LayerNorm(d_model)
        logging.info(
            "RankMixerBlock: mode=%s, ffn_type=%s, tokens=%s, "
            "d_model=%s, hidden_mult=%s",
            self.mode,
            self.ffn_type,
            self.T,
            self.D,
            hidden_mult,
        )

    def token_mixing(self, Q: torch.Tensor) -> torch.Tensor:
        """Performs parameter-free token mixing via reshape and transpose.

        Steps:
        1. Splits channels into T subspaces: (B, T, D) -> (B, T, T, d_sub).
        2. Swaps token and subspace axes: (B, token, h, d_sub) -> (B, h, token, d_sub).
        3. Flattens back: (B, T, D).

        Args:
            Q: (B, T, D)

        Returns:
            Mixed tensor of shape (B, T, D).
        """
        B, T, D = Q.shape

        # (B, T, D) -> (B, T, T, d_sub)
        Q_split = Q.view(B, T, self.T, self.d_sub)

        # (B, token, h, d_sub) -> (B, h, token, d_sub)
        Q_rewired = Q_split.transpose(1, 2).contiguous()

        # (B, T, T, d_sub) -> (B, T, D)
        Q_hat = Q_rewired.view(B, T, D)
        return Q_hat

    def forward(self, Q: torch.Tensor) -> torch.Tensor:
        """Applies query boosting: token mixing, FFN, and residual connection.

        Args:
            Q: (B, T, D) where T = Nq + Nns.

        Returns:
            Boosted tensor of shape (B, T, D).
        """
        if self.mode == 'none':
            return Q
        if Q.ndim != 3 or Q.shape[1] != self.T or Q.shape[2] != self.D:
            raise ValueError(
                f"RankMixerBlock expected [B, {self.T}, {self.D}], got {tuple(Q.shape)}"
            )

        # Token Mixing (parameter-free rewire) or identity
        if self.mode == 'full':
            Q_hat = self.token_mixing(Q)
        else:  # 'ffn_only'
            Q_hat = Q

        if self.ffn_type == 'per_token':
            Q_e = torch.stack(
                [ffn(Q_hat[:, i, :]) for i, ffn in enumerate(self.token_ffns)],
                dim=1,
            )
        else:
            x = self.norm(Q_hat)
            x = self.fc1(x)
            x = F.gelu(x)
            x = self.dropout(x)
            Q_e = self.fc2(x)

        # Residual from original Q
        Q_boost = Q + Q_e
        Q_boost = self.post_norm(Q_boost)
        return Q_boost


class TimeTokenBuilder(nn.Module):
    """Compress request hour-of-day, per-seq time stats, and per-seq
    activity flags into a single (B, 1, D) time-context token.

    The token is consumed by DualQGenerator so query construction can
    condition on temporal context that is not directly attached to any
    sequence position.
    """

    def __init__(
        self,
        num_sequences: int,
        d_model: int,
        hod_dim: int,
        ts_stat_dim: int = TS_STAT_DIM,
        hidden_mult: int = 2,
    ) -> None:
        super().__init__()
        in_dim = hod_dim + num_sequences * ts_stat_dim + num_sequences
        self.proj = nn.Sequential(
            nn.LayerNorm(in_dim),
            nn.Linear(in_dim, d_model * hidden_mult),
            nn.SiLU(),
            nn.Linear(d_model * hidden_mult, d_model),
            nn.LayerNorm(d_model),
        )

    def forward(
        self,
        hod_feats: torch.Tensor,
        ts_stat_list: List[torch.Tensor],
        seq_lens_list: List[torch.Tensor],
    ) -> torch.Tensor:
        dtype = hod_feats.dtype
        device = hod_feats.device
        activity = torch.stack(
            [(lens.to(device) > 0).to(dtype) for lens in seq_lens_list], dim=1
        )
        stat_flat = torch.cat(
            [stat.to(device=device, dtype=dtype) for stat in ts_stat_list], dim=1
        )
        feats = torch.cat([hod_feats, stat_flat, activity], dim=1)
        return self.proj(feats).unsqueeze(1)


class DualQGenerator(nn.Module):
    """Build per-side query tokens from NS tokens and an auxiliary time
    token.

    The user/item arms are kept asymmetric: each side has its own number
    of tokens, its own KV projection, and its own attention head. The
    output is two query stacks that downstream HyFormer blocks consume
    separately.
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        num_sequences: int,
        ts_stat_dim: int = TS_STAT_DIM,
        dropout: float = 0.0,
        user_q_tokens: int = 2,
        item_q_tokens: int = 1,
    ) -> None:
        super().__init__()
        self.num_sequences = num_sequences
        self.user_q_tokens = user_q_tokens
        self.item_q_tokens = item_q_tokens
        self.total_q_tokens = user_q_tokens + item_q_tokens

        self.user_pool_score = nn.Linear(d_model, user_q_tokens)
        self.item_pool_score = nn.Linear(d_model, item_q_tokens)
        self.cross_user_view = CrossAttention(
            d_model=d_model, num_heads=num_heads, dropout=dropout, ln_mode="pre"
        )
        self.cross_item_view = CrossAttention(
            d_model=d_model, num_heads=num_heads, dropout=dropout, ln_mode="pre"
        )
        self.film_per_domain = nn.ModuleList(
            [
                nn.Sequential(
                    nn.LayerNorm(ts_stat_dim),
                    nn.Linear(ts_stat_dim, d_model),
                    nn.SiLU(),
                    nn.Linear(d_model, 2 * d_model),
                )
                for _ in range(num_sequences)
            ]
        )
        for film in self.film_per_domain:
            nn.init.zeros_(film[-1].weight)
            nn.init.zeros_(film[-1].bias)

    @staticmethod
    def _multi_attn_pool(score_head: nn.Linear, tokens: torch.Tensor) -> torch.Tensor:
        scores = score_head(tokens)  # (B, L, K)
        weights = torch.softmax(scores, dim=1)
        return torch.einsum("blk,bld->bkd", weights, tokens)

    def forward(
        self,
        user_ns: torch.Tensor,
        item_ns: torch.Tensor,
        time_token: torch.Tensor,
        ts_stat_feats_list: List[torch.Tensor],
        item_time_context: Optional[torch.Tensor] = None,
    ) -> list:
        context = time_token if item_time_context is None else torch.cat(
            [time_token, item_time_context], dim=1
        )
        user_ns_kv = torch.cat([user_ns, context], dim=1)
        item_ns_kv = torch.cat([item_ns, context], dim=1)

        user_cross = self.cross_user_view(user_ns, item_ns_kv)
        item_cross = self.cross_item_view(item_ns, user_ns_kv)
        user_q = self._multi_attn_pool(self.user_pool_score, user_cross)
        item_q = self._multi_attn_pool(self.item_pool_score, item_cross)
        q_base = torch.cat([user_q, item_q], dim=1)

        q_tokens_list = []
        for i, ts_stat in enumerate(ts_stat_feats_list):
            gamma_beta = self.film_per_domain[i](ts_stat.to(q_base.device))
            gamma, beta = gamma_beta.chunk(2, dim=-1)
            q_tokens_list.append(q_base * (1 + gamma.unsqueeze(1)) + beta.unsqueeze(1))
        return q_tokens_list


class DualQWithPairContextGenerator(nn.Module):
    """DualQGenerator fused with NSAttentiveUICross pair context.

    Combines DualQ's cross-view attention + multi-attn pool + FiLM per domain
    with NSAttentiveUICrossQueryGenerator's typed pair tokens and UI summary.
    The pair context enriches the KV used in cross-view attention.
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        num_sequences: int,
        ts_stat_dim: int = TS_STAT_DIM,
        dropout: float = 0.0,
        user_q_tokens: int = 2,
        item_q_tokens: int = 1,
        # Pair context params (from ns_attn_ui_cross)
        num_user_int_tokens: int = 0,
        num_user_dense_tokens: int = 0,
        num_item_int_tokens: int = 0,
        num_item_dense_tokens: int = 0,
        ui_pair_hidden_mult: int = 2,
    ) -> None:
        super().__init__()
        self.num_sequences = num_sequences
        self.user_q_tokens = user_q_tokens
        self.item_q_tokens = item_q_tokens
        self.total_q_tokens = user_q_tokens + item_q_tokens

        # --- DualQ core: cross-view attention + multi-attn pool ---
        self.user_pool_score = nn.Linear(d_model, user_q_tokens)
        self.item_pool_score = nn.Linear(d_model, item_q_tokens)
        self.cross_user_view = CrossAttention(
            d_model=d_model, num_heads=num_heads, dropout=dropout, ln_mode="pre"
        )
        self.cross_item_view = CrossAttention(
            d_model=d_model, num_heads=num_heads, dropout=dropout, ln_mode="pre"
        )

        # --- FiLM per domain ---
        self.film_per_domain = nn.ModuleList([
            nn.Sequential(
                nn.LayerNorm(ts_stat_dim),
                nn.Linear(ts_stat_dim, d_model),
                nn.SiLU(),
                nn.Linear(d_model, 2 * d_model),
            )
            for _ in range(num_sequences)
        ])
        for film in self.film_per_domain:
            nn.init.zeros_(film[-1].weight)
            nn.init.zeros_(film[-1].bias)

        # --- Pair context (from ns_attn_ui_cross) ---
        self.num_user_int_tokens = int(num_user_int_tokens)
        self.num_user_dense_tokens = int(num_user_dense_tokens)
        self.num_item_int_tokens = int(num_item_int_tokens)
        self.num_item_dense_tokens = int(num_item_dense_tokens)

        pair_hidden_dim = ui_pair_hidden_mult * d_model
        def make_pair_mlp() -> nn.Sequential:
            return nn.Sequential(
                nn.Linear(4 * d_model, pair_hidden_dim),
                nn.SiLU(),
                nn.Linear(pair_hidden_dim, d_model),
                nn.LayerNorm(d_model),
            )

        self.ui_pair_types = ("DD", "DI", "ID", "II")
        self.typed_pair_mlps = nn.ModuleDict({
            t: make_pair_mlp() for t in self.ui_pair_types
        })
        self.typed_summary_slots = nn.Parameter(torch.empty(4, d_model))
        self.typed_summary_attn = nn.MultiheadAttention(
            d_model, num_heads, dropout=dropout, batch_first=True
        )
        self.typed_summary_norm = nn.LayerNorm(d_model)
        self.pair_dropout = nn.Dropout(dropout)
        nn.init.xavier_normal_(self.typed_summary_slots)

    @staticmethod
    def _multi_attn_pool(score_head: nn.Linear, tokens: torch.Tensor) -> torch.Tensor:
        scores = score_head(tokens)  # (B, L, K)
        weights = torch.softmax(scores, dim=1)
        return torch.einsum("blk,bld->bkd", weights, tokens)

    def _build_typed_pair_tokens(
        self,
        user_ns: torch.Tensor,
        item_ns: torch.Tensor,
    ) -> torch.Tensor:
        """Build typed pair tokens and pool into UI summary."""
        # Split user/item into int/dense parts
        user_int = user_ns[:, :self.num_user_int_tokens, :]
        user_dense = user_ns[:, self.num_user_int_tokens:
                                self.num_user_int_tokens + self.num_user_dense_tokens, :]
        item_int = item_ns[:, :self.num_item_int_tokens, :]
        item_dense = item_ns[:, self.num_item_int_tokens:
                                self.num_item_int_tokens + self.num_item_dense_tokens, :]

        # Build typed pair tokens
        pair_by_type = {}
        for type_name in self.ui_pair_types:
            if type_name == "DD":
                u, i = user_dense, item_dense
            elif type_name == "DI":
                u, i = user_dense, item_int
            elif type_name == "ID":
                u, i = user_int, item_dense
            else:  # II
                u, i = user_int, item_int
            B, Nu, D = u.shape
            Ni = i.shape[1]
            u_exp = u.unsqueeze(2).expand(B, Nu, Ni, D)
            i_exp = i.unsqueeze(1).expand(B, Nu, Ni, D)
            pair_in = torch.cat([u_exp, i_exp, u_exp * i_exp, torch.abs(u_exp - i_exp)], dim=-1)
            pair_by_type[type_name] = self.typed_pair_mlps[type_name](pair_in).reshape(B, Nu * Ni, D)

        # Pool into typed summary
        all_pairs = torch.cat(list(pair_by_type.values()), dim=1)
        summaries = []
        offset = 0
        for type_idx, type_name in enumerate(self.ui_pair_types):
            pair_tok = pair_by_type[type_name]
            np_ = pair_tok.shape[1]
            B = pair_tok.shape[0]
            slot = self.typed_summary_slots[type_idx:type_idx + 1]
            slot = slot.unsqueeze(0).expand(B, -1, -1)
            summary, _ = self.typed_summary_attn(
                slot, pair_tok, pair_tok, need_weights=False
            )
            summaries.append(self.typed_summary_norm(slot + self.pair_dropout(summary)))
            offset += np_
        return torch.cat(summaries, dim=1)  # (B, 4, D)

    def forward(
        self,
        user_ns: torch.Tensor,
        item_ns: torch.Tensor,
        time_token: torch.Tensor,
        ts_stat_feats_list: List[torch.Tensor],
        item_time_context: Optional[torch.Tensor] = None,
    ) -> list:
        # 1. Build pair context
        ui_summary = self._build_typed_pair_tokens(user_ns, item_ns)  # (B, 4, D)

        # 2. Build context = time_token + pair_summary
        context = torch.cat([time_token, ui_summary], dim=1)
        if item_time_context is not None:
            context = torch.cat([context, item_time_context], dim=1)

        # 3. Cross-view attention with enriched context
        user_ns_kv = torch.cat([user_ns, context], dim=1)
        item_ns_kv = torch.cat([item_ns, context], dim=1)

        user_cross = self.cross_user_view(user_ns, item_ns_kv)
        item_cross = self.cross_item_view(item_ns, user_ns_kv)

        # 4. Multi-attn pool → Q tokens
        user_q = self._multi_attn_pool(self.user_pool_score, user_cross)
        item_q = self._multi_attn_pool(self.item_pool_score, item_cross)
        q_base = torch.cat([user_q, item_q], dim=1)

        # 5. FiLM per domain
        q_tokens_list = []
        for i, ts_stat in enumerate(ts_stat_feats_list):
            gamma_beta = self.film_per_domain[i](ts_stat.to(q_base.device))
            gamma, beta = gamma_beta.chunk(2, dim=-1)
            q_tokens_list.append(q_base * (1 + gamma.unsqueeze(1)) + beta.unsqueeze(1))
        return q_tokens_list


class DualQMultiSeqHyFormerBlock(nn.Module):
    """One HyFormer block for the DualQ Q-only fusion path.

    Compared to MultiSeqHyFormerBlock, this variant mixes only Q tokens
    in the RankMixer (NS tokens are consumed by DualQGenerator upstream).
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        num_queries: int,
        num_sequences: int,
        seq_encoder_type: str = 'swiglu',
        hidden_mult: int = 4,
        dropout: float = 0.0,
        top_k: int = 50,
        causal: bool = False,
        rank_mixer_mode: str = 'full',
    ) -> None:
        super().__init__()
        self.num_sequences = num_sequences
        self.num_queries = num_queries

        self.seq_encoders = nn.ModuleList([
            create_sequence_encoder(
                encoder_type=seq_encoder_type,
                d_model=d_model,
                num_heads=num_heads,
                hidden_mult=hidden_mult,
                dropout=dropout,
                top_k=top_k,
                causal=causal,
            )
            for _ in range(num_sequences)
        ])

        self.cross_attns = nn.ModuleList([
            CrossAttention(
                d_model=d_model, num_heads=num_heads, dropout=dropout, ln_mode='pre'
            )
            for _ in range(num_sequences)
        ])

        # RankMixer only mixes Q tokens; NS tokens are consumed by DualQGenerator.
        n_total = num_queries * num_sequences
        self.mixer = RankMixerBlock(
            d_model=d_model,
            n_total=n_total,
            hidden_mult=hidden_mult,
            dropout=dropout,
            mode=rank_mixer_mode,
        )

    def forward(
        self,
        q_tokens_list: list,
        seq_tokens_list: list,
        seq_padding_masks: list,
        rope_cos_list: Optional[List[torch.Tensor]] = None,
        rope_sin_list: Optional[List[torch.Tensor]] = None,
    ) -> Tuple[list, list, list]:
        S = self.num_sequences
        Nq = self.num_queries

        # 1. Independent Sequence Evolution per sequence
        next_seqs = []
        next_masks = []
        for i in range(S):
            rc = rope_cos_list[i] if rope_cos_list is not None else None
            rs = rope_sin_list[i] if rope_sin_list is not None else None
            result = self.seq_encoders[i](
                seq_tokens_list[i], seq_padding_masks[i],
                rope_cos=rc, rope_sin=rs,
            )
            next_seq_i, mask_i = result
            next_seqs.append(next_seq_i)
            next_masks.append(mask_i)

        # 2. Independent Query Decoding per sequence
        decoded_qs = []
        for i in range(S):
            rc = rope_cos_list[i] if rope_cos_list is not None else None
            rs = rope_sin_list[i] if rope_sin_list is not None else None
            decoded_q_i = self.cross_attns[i](
                q_tokens_list[i], next_seqs[i], next_masks[i],
                rope_cos=rc, rope_sin=rs,
            )
            decoded_qs.append(decoded_q_i)

        # 3. Token Fusion: concatenate only decoded Q tokens.
        combined = torch.cat(decoded_qs, dim=1)  # (B, Nq*S, D)

        # 4. Query Boosting
        boosted = self.mixer(combined)  # (B, Nq*S, D)

        # 5. Split back into per-sequence Q.
        next_q_list = []
        for i in range(S):
            next_q_list.append(boosted[:, i * Nq : (i + 1) * Nq, :])

        return next_q_list, next_seqs, next_masks


class MultiSeqQueryGenerator(nn.Module):
    """Multi-sequence query generation module.

    Generates Q tokens independently for each sequence:
    For each sequence i:
        GlobalInfo_i = Concat(F1..FM, MeanPool(Seq_i))
        Q_i = [FFN_{i,1}(GlobalInfo_i), ..., FFN_{i,N}(GlobalInfo_i)]
    """

    _POOL_VIEWS = {'mean': 1, 'multi': 4}

    def __init__(
        self,
        d_model: int,
        num_ns: int,
        num_queries: int,
        num_sequences: int,
        hidden_mult: int = 4,
        query_pool_type: str = 'mean',
        recent_k: int = 5,
    ) -> None:
        super().__init__()
        self.num_queries = num_queries
        self.num_sequences = num_sequences
        self.d_model = d_model
        self.query_pool_type = query_pool_type
        self.recent_k = recent_k

        global_info_dim = (num_ns + self._POOL_VIEWS.get(query_pool_type, 1)) * d_model

        # LayerNorm on global_info to prevent gradient explosion from large-dim concat
        self.global_info_norm = nn.LayerNorm(global_info_dim)

        # Each sequence has N independent FFNs
        self.query_ffns_per_seq = nn.ModuleList([
            nn.ModuleList([
                nn.Sequential(
                    nn.Linear(global_info_dim, d_model * hidden_mult),
                    nn.SiLU(),
                    nn.Linear(d_model * hidden_mult, d_model),
                    nn.LayerNorm(d_model),
                )
                for _ in range(num_queries)
            ])
            for _ in range(num_sequences)
        ])

    @staticmethod
    def _masked_average(tokens: torch.Tensor, padding_mask: torch.Tensor) -> torch.Tensor:
        weights = (~padding_mask).unsqueeze(-1).to(tokens.dtype)
        return (tokens * weights).sum(dim=1) / weights.sum(dim=1).clamp(min=1)

    def forward(
        self,
        ns_tokens: torch.Tensor,
        seq_tokens_list: list,
        seq_padding_masks: list,
        item_ns_tokens: Optional[torch.Tensor] = None,
    ) -> list:
        """Generates query tokens for each sequence.

        Args:
            ns_tokens: (B, M, D), shared NS tokens.
            seq_tokens_list: List of (B, L_i, D) tensors, length S.
            seq_padding_masks: List of (B, L_i) masks, length S. True
                indicates padding.

        Returns:
            List of (B, Nq, D) query token tensors, length S.
        """
        B = ns_tokens.shape[0]
        D = self.d_model
        ns_flat = ns_tokens.view(B, -1)  # (B, M*D)
        item_repr = None
        if self.query_pool_type == 'multi' and item_ns_tokens is not None:
            item_repr = item_ns_tokens.mean(dim=1)

        q_tokens_list = []
        for i in range(self.num_sequences):
            seq = seq_tokens_list[i]
            pad_mask = seq_padding_masks[i]
            global_mean = self._masked_average(seq, pad_mask)

            if self.query_pool_type == 'multi':
                valid_f = (~pad_mask).unsqueeze(-1).to(seq.dtype)
                k = min(self.recent_k, seq.shape[1])
                recent_f = valid_f[:, :k, :]
                recent_pool = (seq[:, :k, :] * recent_f).sum(1) / recent_f.sum(1).clamp(min=1)

                global_max = seq.masked_fill(pad_mask.unsqueeze(-1), float('-inf')).max(dim=1).values
                global_max = torch.where(torch.isinf(global_max), torch.zeros_like(global_max), global_max)

                if item_repr is None:
                    target_pool = global_mean
                else:
                    all_pad = pad_mask.all(dim=1, keepdim=True)
                    scores = (seq * item_repr.unsqueeze(1)).sum(-1)
                    scores = scores.masked_fill(pad_mask, float('-inf')).masked_fill(all_pad, 0.0)
                    weights = torch.softmax(scores / (D ** 0.5), dim=-1).unsqueeze(-1)
                    target_pool = (seq * weights).sum(1).masked_fill(all_pad, 0.0)

                seq_pooled = torch.cat([recent_pool, global_mean, global_max, target_pool], dim=-1)
            else:
                seq_pooled = global_mean

            # GlobalInfo_i = Concat(NS_flat, seq_pooled_i)
            global_info = torch.cat([ns_flat, seq_pooled], dim=-1)  # (B, (M+1)*D)
            global_info = self.global_info_norm(global_info)

            # Generate N query tokens
            queries = [ffn(global_info) for ffn in self.query_ffns_per_seq[i]]
            q_tokens = torch.stack(queries, dim=1)  # (B, Nq, D)
            q_tokens_list.append(q_tokens)

        return q_tokens_list


# ═══════════════════════════════════════════════════════════════════════════════
# Sequence Encoders
# ═══════════════════════════════════════════════════════════════════════════════


class NSAttentiveUICrossQueryGenerator(nn.Module):
    """Query generator with explicit user-item pair context attention."""

    _POOL_VIEWS = {'mean': 1, 'multi': 4}
    _CONTEXT_KINDS = {'user', 'item', 'pair', 'summary'}
    _TARGET_POOL_TYPES = {'ui_summary', 'item_mean', 'none'}

    def __init__(
        self,
        d_model: int,
        num_ns: int,
        num_queries: int,
        num_sequences: int,
        hidden_mult: int = 4,
        query_pool_type: str = 'multi',
        recent_k: int = 5,
        num_user_tokens: int = 0,
        num_item_tokens: int = 0,
        ui_pair_hidden_mult: int = 2,
        ui_summary_tokens: Optional[int] = None,
        ns_query_attn_heads: int = 4,
        ns_query_attn_layers: int = 1,
        ns_query_context: str = 'user,item,pair,summary',
        seq_target_pool_type: str = 'ui_summary',
        ui_summary_mode: str = 'free',
        num_user_int_tokens: int = 0,
        num_user_dense_tokens: int = 0,
        num_item_int_tokens: int = 0,
        num_item_dense_tokens: int = 0,
        num_extra_user_tokens: int = 0,
        dropout: float = 0.0,
    ) -> None:
        super().__init__()
        if num_user_tokens <= 0 or num_item_tokens <= 0:
            raise ValueError("num_user_tokens and num_item_tokens must both be positive")
        if num_user_tokens + num_item_tokens != num_ns:
            raise ValueError(
                f"num_user_tokens + num_item_tokens must equal num_ns: "
                f"{num_user_tokens}+{num_item_tokens}!={num_ns}"
            )
        if query_pool_type not in self._POOL_VIEWS:
            raise ValueError(f"query_pool_type must be one of {sorted(self._POOL_VIEWS)}")
        if d_model % ns_query_attn_heads != 0:
            raise ValueError(
                f"d_model={d_model} must be divisible by ns_query_attn_heads={ns_query_attn_heads}"
            )
        if ns_query_attn_layers < 1:
            raise ValueError("ns_query_attn_layers must be >= 1")
        if seq_target_pool_type not in self._TARGET_POOL_TYPES:
            raise ValueError(
                f"seq_target_pool_type must be one of {sorted(self._TARGET_POOL_TYPES)}"
            )
        if ui_summary_mode not in {'free', 'typed'}:
            raise ValueError("ui_summary_mode must be 'free' or 'typed'")

        context_kinds = {
            part.strip().lower()
            for part in ns_query_context.split(',')
            if part.strip()
        }
        unknown_context = context_kinds - self._CONTEXT_KINDS
        if unknown_context:
            raise ValueError(
                f"Unknown ns_query_context entries: {sorted(unknown_context)}; "
                f"supported={sorted(self._CONTEXT_KINDS)}"
            )
        if not context_kinds:
            raise ValueError("ns_query_context must select at least one context kind")

        self.d_model = d_model
        self.num_ns = num_ns
        self.num_queries = num_queries
        self.num_sequences = num_sequences
        self.query_pool_type = query_pool_type
        self.recent_k = recent_k
        self.num_user_tokens = num_user_tokens
        self.num_item_tokens = num_item_tokens
        self.ui_summary_mode = ui_summary_mode
        self.num_user_int_tokens = int(num_user_int_tokens)
        self.num_user_dense_tokens = int(num_user_dense_tokens)
        self.num_item_int_tokens = int(num_item_int_tokens)
        self.num_item_dense_tokens = int(num_item_dense_tokens)
        requested_ui_summary_tokens = (
            0 if ui_summary_tokens is None else int(ui_summary_tokens)
        )
        if self.ui_summary_mode == 'typed':
            if num_queries != 4:
                raise ValueError(
                    f"typed ui_summary_mode requires num_queries == 4, got {num_queries}"
                )
            if requested_ui_summary_tokens not in {0, 4}:
                raise ValueError(
                    "typed ui_summary_mode requires ui_summary_tokens to be 0 or 4, "
                    f"got {requested_ui_summary_tokens}"
                )
            if self.num_user_int_tokens <= 0:
                raise ValueError(
                    "typed ui_summary_mode requires num_user_int_tokens > 0"
                )
            if self.num_user_dense_tokens <= 0:
                raise ValueError(
                    "typed ui_summary_mode requires num_user_dense_tokens > 0"
                )
            if self.num_item_int_tokens <= 0:
                raise ValueError(
                    "typed ui_summary_mode requires num_item_int_tokens > 0"
                )
            if self.num_item_dense_tokens <= 0:
                raise ValueError(
                    "typed ui_summary_mode requires num_item_dense_tokens > 0"
                )
            if self.num_user_int_tokens + self.num_user_dense_tokens + num_extra_user_tokens != num_user_tokens:
                raise ValueError(
                    "typed ui_summary_mode requires num_user_int_tokens + "
                    "num_user_dense_tokens + num_extra_user_tokens to equal num_user_tokens: "
                    f"{self.num_user_int_tokens}+{self.num_user_dense_tokens}+{num_extra_user_tokens}!={num_user_tokens}"
                )
            if self.num_item_int_tokens + self.num_item_dense_tokens != num_item_tokens:
                raise ValueError(
                    "typed ui_summary_mode requires num_item_int_tokens + "
                    "num_item_dense_tokens to equal num_item_tokens: "
                    f"{self.num_item_int_tokens}+{self.num_item_dense_tokens}!={num_item_tokens}"
                )
            self.ui_summary_tokens = 4
        else:
            self.ui_summary_tokens = (
                num_queries if requested_ui_summary_tokens <= 0 else requested_ui_summary_tokens
            )
        self.context_kinds = context_kinds
        self.seq_target_pool_type = seq_target_pool_type
        self.dropout = nn.Dropout(dropout)

        pair_hidden_dim = ui_pair_hidden_mult * d_model
        def make_pair_mlp() -> nn.Sequential:
            return nn.Sequential(
                nn.Linear(4 * d_model, pair_hidden_dim),
                nn.SiLU(),
                nn.Linear(pair_hidden_dim, d_model),
                nn.LayerNorm(d_model),
            )

        self.ui_pair_types = ("DD", "DI", "ID", "II")
        if self.ui_summary_mode == 'typed':
            self.typed_pair_mlps = nn.ModuleDict({
                type_name: make_pair_mlp() for type_name in self.ui_pair_types
            })
            self.typed_summary_slots = nn.Parameter(torch.empty(4, d_model))
            self.typed_summary_attn = nn.MultiheadAttention(
                d_model, ns_query_attn_heads, dropout=dropout, batch_first=True
            )
            self.typed_summary_norm = nn.LayerNorm(d_model)
        else:
            self.pair_mlp = make_pair_mlp()
            self.ui_summary_slots = nn.Parameter(torch.empty(self.ui_summary_tokens, d_model))
            self.ui_summary_attn = nn.MultiheadAttention(
                d_model, ns_query_attn_heads, dropout=dropout, batch_first=True
            )
            self.ui_summary_norm = nn.LayerNorm(d_model)

        self.domain_embeddings = nn.Parameter(torch.empty(num_sequences, d_model))
        self.query_slot_embeddings = nn.Parameter(torch.empty(num_queries, d_model))
        self.seed_norm = nn.LayerNorm(d_model)

        pool_dim = self._POOL_VIEWS[query_pool_type] * d_model
        self.seq_ctx_proj = nn.ModuleList([
            nn.Sequential(
                nn.Linear(pool_dim, d_model),
                nn.LayerNorm(d_model),
                nn.SiLU(),
            )
            for _ in range(num_sequences)
        ])

        self.user_type_emb = nn.Parameter(torch.empty(d_model))
        self.item_type_emb = nn.Parameter(torch.empty(d_model))
        if self.ui_summary_mode == 'typed':
            self.typed_pair_type_emb = nn.Parameter(torch.empty(4, d_model))
            self.typed_summary_type_emb = nn.Parameter(torch.empty(4, d_model))
        else:
            self.pair_type_emb = nn.Parameter(torch.empty(d_model))
            self.summary_type_emb = nn.Parameter(torch.empty(d_model))

        self.summary_to_query_attn = None
        self.summary_to_query_norm = None
        if self.ui_summary_mode == 'free' and self.ui_summary_tokens != num_queries:
            self.summary_to_query_attn = nn.MultiheadAttention(
                d_model, ns_query_attn_heads, dropout=dropout, batch_first=True
            )
            self.summary_to_query_norm = nn.LayerNorm(d_model)

        self.cross_attn_layers = nn.ModuleList([
            nn.MultiheadAttention(
                d_model, ns_query_attn_heads, dropout=dropout, batch_first=True
            )
            for _ in range(ns_query_attn_layers)
        ])
        self.cross_attn_norms = nn.ModuleList([
            nn.LayerNorm(d_model) for _ in range(ns_query_attn_layers)
        ])
        self.cross_ffns = nn.ModuleList([
            nn.Sequential(
                nn.Linear(d_model, hidden_mult * d_model),
                nn.SiLU(),
                nn.Linear(hidden_mult * d_model, d_model),
            )
            for _ in range(ns_query_attn_layers)
        ])
        self.cross_ffn_norms = nn.ModuleList([
            nn.LayerNorm(d_model) for _ in range(ns_query_attn_layers)
        ])

        self.reset_parameters()

    def reset_parameters(self) -> None:
        if self.ui_summary_mode == 'typed':
            nn.init.xavier_normal_(self.typed_summary_slots)
            nn.init.normal_(self.typed_pair_type_emb, std=0.02)
            nn.init.normal_(self.typed_summary_type_emb, std=0.02)
        else:
            nn.init.xavier_normal_(self.ui_summary_slots)
        nn.init.xavier_normal_(self.domain_embeddings)
        nn.init.xavier_normal_(self.query_slot_embeddings)
        nn.init.normal_(self.user_type_emb, std=0.02)
        nn.init.normal_(self.item_type_emb, std=0.02)
        if self.ui_summary_mode == 'free':
            nn.init.normal_(self.pair_type_emb, std=0.02)
            nn.init.normal_(self.summary_type_emb, std=0.02)

    @staticmethod
    def _masked_average(tokens: torch.Tensor, padding_mask: torch.Tensor) -> torch.Tensor:
        weights = (~padding_mask).unsqueeze(-1).to(tokens.dtype)
        return (tokens * weights).sum(dim=1) / weights.sum(dim=1).clamp(min=1)

    def _build_pair_tokens(
        self,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
    ) -> torch.Tensor:
        B, Nu, D = user_tokens.shape
        Ni = item_tokens.shape[1]
        u = user_tokens.unsqueeze(2).expand(B, Nu, Ni, D)
        i = item_tokens.unsqueeze(1).expand(B, Nu, Ni, D)
        pair_in = torch.cat([u, i, u * i, torch.abs(u - i)], dim=-1)
        return self.pair_mlp(pair_in).reshape(B, Nu * Ni, D)

    def _build_pair_tokens_for_type(
        self,
        user_part: torch.Tensor,
        item_part: torch.Tensor,
        pair_mlp: nn.Module,
    ) -> torch.Tensor:
        B, Nu, D = user_part.shape
        Ni = item_part.shape[1]
        u = user_part.unsqueeze(2).expand(B, Nu, Ni, D)
        i = item_part.unsqueeze(1).expand(B, Nu, Ni, D)
        pair_in = torch.cat([u, i, u * i, torch.abs(u - i)], dim=-1)
        return pair_mlp(pair_in).reshape(B, Nu * Ni, D)

    def _split_typed_ui_tokens(
        self,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
    ) -> tuple:
        user_int = user_tokens[:, :self.num_user_int_tokens, :]
        user_dense = user_tokens[:, self.num_user_int_tokens:, :]
        item_int = item_tokens[:, :self.num_item_int_tokens, :]
        item_dense = item_tokens[:, self.num_item_int_tokens:, :]
        return user_int, user_dense, item_int, item_dense

    def _build_typed_pair_tokens(
        self,
        user_int: torch.Tensor,
        user_dense: torch.Tensor,
        item_int: torch.Tensor,
        item_dense: torch.Tensor,
    ) -> dict:
        return {
            "DD": self._build_pair_tokens_for_type(
                user_dense, item_dense, self.typed_pair_mlps["DD"]
            ),
            "DI": self._build_pair_tokens_for_type(
                user_dense, item_int, self.typed_pair_mlps["DI"]
            ),
            "ID": self._build_pair_tokens_for_type(
                user_int, item_dense, self.typed_pair_mlps["ID"]
            ),
            "II": self._build_pair_tokens_for_type(
                user_int, item_int, self.typed_pair_mlps["II"]
            ),
        }

    def _pool_ui_summary(self, pair_tokens: torch.Tensor) -> torch.Tensor:
        B = pair_tokens.shape[0]
        slots = self.ui_summary_slots.unsqueeze(0).expand(B, -1, -1)
        summary, _ = self.ui_summary_attn(slots, pair_tokens, pair_tokens, need_weights=False)
        return self.ui_summary_norm(slots + self.dropout(summary))

    def _pool_typed_ui_summary(self, pair_by_type: dict) -> torch.Tensor:
        summaries = []
        for type_idx, type_name in enumerate(self.ui_pair_types):
            pair_tokens = pair_by_type[type_name]
            B = pair_tokens.shape[0]
            slot = self.typed_summary_slots[type_idx:type_idx + 1]
            slot = slot.unsqueeze(0).expand(B, -1, -1)
            summary, _ = self.typed_summary_attn(
                slot, pair_tokens, pair_tokens, need_weights=False
            )
            summaries.append(self.typed_summary_norm(slot + self.dropout(summary)))
        return torch.cat(summaries, dim=1)

    def _summary_for_queries(self, ui_summary_tokens: torch.Tensor) -> torch.Tensor:
        if ui_summary_tokens.shape[1] == self.num_queries:
            return ui_summary_tokens
        B = ui_summary_tokens.shape[0]
        slots = self.query_slot_embeddings.unsqueeze(0).expand(B, -1, -1)
        summary, _ = self.summary_to_query_attn(
            slots, ui_summary_tokens, ui_summary_tokens, need_weights=False
        )
        return self.summary_to_query_norm(slots + self.dropout(summary))

    def _pool_sequence(
        self,
        seq: torch.Tensor,
        pad_mask: torch.Tensor,
        target_repr: Optional[torch.Tensor],
    ) -> torch.Tensor:
        D = self.d_model
        global_mean = self._masked_average(seq, pad_mask)
        if self.query_pool_type == 'mean':
            return global_mean

        valid_f = (~pad_mask).unsqueeze(-1).to(seq.dtype)
        k = min(self.recent_k, seq.shape[1])
        recent_f = valid_f[:, :k, :]
        recent_pool = (seq[:, :k, :] * recent_f).sum(1) / recent_f.sum(1).clamp(min=1)

        global_max = seq.masked_fill(pad_mask.unsqueeze(-1), float('-inf')).max(dim=1).values
        global_max = torch.where(torch.isinf(global_max), torch.zeros_like(global_max), global_max)

        if target_repr is None:
            target_pool = global_mean
        else:
            all_pad = pad_mask.all(dim=1, keepdim=True)
            scores = (seq * target_repr.unsqueeze(1)).sum(-1)
            scores = scores.masked_fill(pad_mask, float('-inf')).masked_fill(all_pad, 0.0)
            weights = torch.softmax(scores / (D ** 0.5), dim=-1).unsqueeze(-1)
            target_pool = (seq * weights).sum(1).masked_fill(all_pad, 0.0)

        return torch.cat([recent_pool, global_mean, global_max, target_pool], dim=-1)

    def _build_context_tokens(
        self,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
        pair_tokens: torch.Tensor,
        ui_summary_tokens: torch.Tensor,
    ) -> torch.Tensor:
        context_parts = []
        if 'user' in self.context_kinds:
            context_parts.append(user_tokens + self.user_type_emb.view(1, 1, -1))
        if 'item' in self.context_kinds:
            context_parts.append(item_tokens + self.item_type_emb.view(1, 1, -1))
        if 'pair' in self.context_kinds:
            context_parts.append(pair_tokens + self.pair_type_emb.view(1, 1, -1))
        if 'summary' in self.context_kinds:
            context_parts.append(ui_summary_tokens + self.summary_type_emb.view(1, 1, -1))
        return torch.cat(context_parts, dim=1)

    def _build_typed_contexts(
        self,
        user_int: torch.Tensor,
        user_dense: torch.Tensor,
        item_int: torch.Tensor,
        item_dense: torch.Tensor,
        pair_by_type: dict,
        ui_summary_tokens: torch.Tensor,
    ) -> dict:
        user_by_type = {
            "DD": user_dense,
            "DI": user_dense,
            "ID": user_int,
            "II": user_int,
        }
        item_by_type = {
            "DD": item_dense,
            "DI": item_int,
            "ID": item_dense,
            "II": item_int,
        }
        typed_contexts = {}
        for type_idx, type_name in enumerate(self.ui_pair_types):
            context_parts = []
            if 'user' in self.context_kinds:
                context_parts.append(
                    user_by_type[type_name] + self.user_type_emb.view(1, 1, -1)
                )
            if 'item' in self.context_kinds:
                context_parts.append(
                    item_by_type[type_name] + self.item_type_emb.view(1, 1, -1)
                )
            if 'pair' in self.context_kinds:
                pair_emb = self.typed_pair_type_emb[type_idx].view(1, 1, -1)
                context_parts.append(pair_by_type[type_name] + pair_emb)
            if 'summary' in self.context_kinds:
                summary_emb = self.typed_summary_type_emb[type_idx].view(1, 1, -1)
                summary = ui_summary_tokens[:, type_idx:type_idx + 1, :]
                context_parts.append(summary + summary_emb)
            typed_contexts[type_name] = torch.cat(context_parts, dim=1)
        return typed_contexts

    def forward(
        self,
        ns_tokens: torch.Tensor,
        seq_tokens_list: list,
        seq_padding_masks: list,
        user_tokens: Optional[torch.Tensor] = None,
        item_tokens: Optional[torch.Tensor] = None,
        item_ns_tokens: Optional[torch.Tensor] = None,
    ) -> list:
        """Generates per-sequence query tokens from explicit UI-cross context."""
        del item_ns_tokens
        if user_tokens is None:
            user_tokens = ns_tokens[:, :self.num_user_tokens, :]
        if item_tokens is None:
            item_tokens = ns_tokens[
                :, self.num_user_tokens:self.num_user_tokens + self.num_item_tokens, :
            ]
        if user_tokens.shape[1] != self.num_user_tokens:
            raise ValueError(
                f"user_tokens has {user_tokens.shape[1]} tokens; expected {self.num_user_tokens}"
            )
        if item_tokens.shape[1] != self.num_item_tokens:
            raise ValueError(
                f"item_tokens has {item_tokens.shape[1]} tokens; expected {self.num_item_tokens}"
            )

        B = ns_tokens.shape[0]
        if self.ui_summary_mode == 'typed':
            user_int, user_dense, item_int, item_dense = self._split_typed_ui_tokens(
                user_tokens, item_tokens
            )
            pair_by_type = self._build_typed_pair_tokens(
                user_int, user_dense, item_int, item_dense
            )
            ui_summary_tokens = self._pool_typed_ui_summary(pair_by_type)
            typed_contexts = self._build_typed_contexts(
                user_int, user_dense, item_int, item_dense, pair_by_type, ui_summary_tokens
            )

            if self.seq_target_pool_type == 'ui_summary':
                target_repr = ui_summary_tokens.mean(dim=1)
            elif self.seq_target_pool_type == 'item_mean':
                target_repr = item_tokens.mean(dim=1)
            else:
                target_repr = None

            q_tokens_list = []
            query_slots = self.query_slot_embeddings.unsqueeze(0).expand(B, -1, -1)
            for i in range(self.num_sequences):
                seq_pooled = self._pool_sequence(
                    seq_tokens_list[i], seq_padding_masks[i], target_repr
                )
                seq_ctx = self.seq_ctx_proj[i](seq_pooled)
                seed_all = (
                    self.domain_embeddings[i].view(1, 1, -1)
                    + query_slots
                    + seq_ctx.unsqueeze(1)
                    + ui_summary_tokens
                )
                seed_all = self.seed_norm(seed_all)

                typed_queries = []
                for type_idx, type_name in enumerate(self.ui_pair_types):
                    h = seed_all[:, type_idx:type_idx + 1, :]
                    context_tokens = typed_contexts[type_name]
                    for attn, attn_norm, ffn, ffn_norm in zip(
                        self.cross_attn_layers,
                        self.cross_attn_norms,
                        self.cross_ffns,
                        self.cross_ffn_norms,
                    ):
                        attn_out, _ = attn(
                            h, context_tokens, context_tokens, need_weights=False
                        )
                        h = attn_norm(h + self.dropout(attn_out))
                        ffn_out = ffn(h)
                        h = ffn_norm(h + self.dropout(ffn_out))
                    typed_queries.append(h)
                q_tokens_list.append(torch.cat(typed_queries, dim=1))

            return q_tokens_list

        pair_tokens = self._build_pair_tokens(user_tokens, item_tokens)
        ui_summary_tokens = self._pool_ui_summary(pair_tokens)
        ui_summary_for_q = self._summary_for_queries(ui_summary_tokens)
        context_tokens = self._build_context_tokens(
            user_tokens, item_tokens, pair_tokens, ui_summary_tokens
        )

        if self.seq_target_pool_type == 'ui_summary':
            target_repr = ui_summary_tokens.mean(dim=1)
        elif self.seq_target_pool_type == 'item_mean':
            target_repr = item_tokens.mean(dim=1)
        else:
            target_repr = None

        q_tokens_list = []
        query_slots = self.query_slot_embeddings.unsqueeze(0).expand(B, -1, -1)
        for i in range(self.num_sequences):
            seq_pooled = self._pool_sequence(seq_tokens_list[i], seq_padding_masks[i], target_repr)
            seq_ctx = self.seq_ctx_proj[i](seq_pooled)
            seed = (
                self.domain_embeddings[i].view(1, 1, -1)
                + query_slots
                + seq_ctx.unsqueeze(1)
                + ui_summary_for_q
            )
            seed = self.seed_norm(seed)

            for attn, attn_norm, ffn, ffn_norm in zip(
                self.cross_attn_layers,
                self.cross_attn_norms,
                self.cross_ffns,
                self.cross_ffn_norms,
            ):
                attn_out, _ = attn(seed, context_tokens, context_tokens, need_weights=False)
                seed = attn_norm(seed + self.dropout(attn_out))
                ffn_out = ffn(seed)
                seed = ffn_norm(seed + self.dropout(ffn_out))

            q_tokens_list.append(seed)

        return q_tokens_list


class SwiGLUEncoder(nn.Module):
    """Efficient attention-free sequence encoder.

    Structure: x + Dropout(SwiGLU(LN(x))).
    """

    def __init__(
        self,
        d_model: int,
        hidden_mult: int = 4,
        dropout: float = 0.0
    ) -> None:
        super().__init__()
        self.norm = nn.LayerNorm(d_model)
        self.swiglu = SwiGLU(d_model, hidden_mult)
        self.dropout = nn.Dropout(dropout)

    def forward(
        self,
        x: torch.Tensor,
        key_padding_mask: Optional[torch.Tensor] = None,
        **kwargs
    ) -> torch.Tensor:
        """Applies the SwiGLU encoder with residual connection.

        Args:
            x: (B, L, D)
            key_padding_mask: (B, L), True indicates padding. Not used by
                this encoder variant.
            **kwargs: Absorbs rope_cos/rope_sin and other unused parameters.

        Returns:
            Tuple of (output tensor of shape (B, L, D), key_padding_mask).
        """
        residual = x
        x = self.norm(x)
        x = self.swiglu(x)
        x = self.dropout(x)
        x = residual + x
        return x, key_padding_mask


class TransformerEncoder(nn.Module):
    """High-capacity sequence encoder with self-attention and RoPE.

    Structure: Standard Transformer Encoder Layer (Pre-LN).
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        hidden_mult: int = 4,
        dropout: float = 0.0
    ) -> None:
        super().__init__()
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)

        self.self_attn = RoPEMultiheadAttention(
            d_model=d_model,
            num_heads=num_heads,
            dropout=dropout,
            rope_on_q=True,
        )

        hidden_dim = d_model * hidden_mult
        self.ffn = nn.Sequential(
            nn.Linear(d_model, hidden_dim),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim, d_model),
            nn.Dropout(dropout)
        )

    def forward(
        self,
        x: torch.Tensor,
        key_padding_mask: Optional[torch.Tensor] = None,
        rope_cos: Optional[torch.Tensor] = None,
        rope_sin: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """Applies one Transformer encoder layer.

        Args:
            x: (B, L, D)
            key_padding_mask: (B, L), True indicates padding positions.
            rope_cos: (1, L, head_dim), RoPE cosine values.
            rope_sin: (1, L, head_dim), RoPE sine values.

        Returns:
            Tuple of (output tensor of shape (B, L, D), key_padding_mask).
        """
        # Self-Attention (Pre-LN) with RoPE
        residual = x
        x = self.norm1(x)
        x, _ = self.self_attn(
            query=x,
            key=x,
            value=x,
            key_padding_mask=key_padding_mask,
            rope_cos=rope_cos,
            rope_sin=rope_sin,
        )
        x = residual + x

        # FFN (Pre-LN)
        residual = x
        x = self.norm2(x)
        x = self.ffn(x)
        x = residual + x

        return x, key_padding_mask

class LongerEncoder(nn.Module):
    """Top-K compressed sequence encoder.

    Adapts behavior based on input length:
    - L > top_k (first MultiSeqHyFormerBlock): Cross Attention.
      Q = latest top_k tokens, K/V = all seq tokens -> output (B, top_k, D).
    - L <= top_k (subsequent MultiSeqHyFormerBlocks): Self Attention.
      Q = K = V = top_k tokens -> output (B, top_k, D).

    Causal mask is only applied among top_k tokens (self-attention layers);
    the first cross-attention layer does not use a causal mask since Q and K
    have different lengths.

    Returns (output, new_key_padding_mask) so downstream can update the mask.
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        top_k: int = 50,
        hidden_mult: int = 4,
        dropout: float = 0.0,
        causal: bool = False
    ) -> None:
        super().__init__()
        self.top_k = top_k
        self.causal = causal

        # Pre-LN for attention
        self.norm_q = nn.LayerNorm(d_model)
        self.norm_kv = nn.LayerNorm(d_model)

        # Shared RoPEMHA for both cross and self attention
        self.attn = RoPEMultiheadAttention(
            d_model=d_model,
            num_heads=num_heads,
            dropout=dropout,
            rope_on_q=True,
        )

        # FFN (Pre-LN + residual)
        self.ffn_norm = nn.LayerNorm(d_model)
        hidden_dim = d_model * hidden_mult
        self.ffn = nn.Sequential(
            nn.Linear(d_model, hidden_dim),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim, d_model),
            nn.Dropout(dropout)
        )

    def _gather_top_k(
        self,
        x: torch.Tensor,
        key_padding_mask: torch.Tensor
    ) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """Selects the latest top_k valid tokens from each sample.

        Args:
            x: (B, L, D)
            key_padding_mask: (B, L), True indicates padding.

        Returns:
            top_k_tokens: (B, top_k, D)
            new_padding_mask: (B, top_k), True indicates padding.
            position_indices: (B, top_k), original position index for each
                selected token, used for Q-side RoPE.
        """
        B, L, D = x.shape
        device = x.device

        # Valid lengths per sample
        valid_len = (~key_padding_mask).sum(dim=1)  # (B,)

        # Input sequences are nearest-first, so the first top_k valid slots are
        # the recent window.
        actual_k = torch.clamp(valid_len, max=self.top_k)  # (B,)

        # Build gather indices: (B, top_k)
        offsets = torch.arange(self.top_k, device=device).unsqueeze(0).expand(B, -1)  # (B, top_k)
        indices = offsets

        # For samples with valid_len < top_k, early indices may exceed valid range;
        # clamp to [0, L-1] and handle via mask below
        indices = torch.clamp(indices, min=0, max=L - 1)

        # Gather: (B, top_k, D)
        indices_expanded = indices.unsqueeze(-1).expand(-1, -1, D)  # (B, top_k, D)
        top_k_tokens = torch.gather(x, dim=1, index=indices_expanded)

        # New padding mask: tail-padding after the valid recent tokens.
        pos_indices = torch.arange(self.top_k, device=device).unsqueeze(0)  # (1, top_k)
        new_padding_mask = pos_indices >= actual_k.unsqueeze(1)  # (B, top_k)

        # Zero out tokens at padding positions
        top_k_tokens = top_k_tokens * (~new_padding_mask).unsqueeze(-1).float()

        # position_indices for Q-side RoPE
        position_indices = indices  # (B, top_k)

        return top_k_tokens, new_padding_mask, position_indices

    def forward(
        self,
        x: torch.Tensor,
        key_padding_mask: Optional[torch.Tensor] = None,
        rope_cos: Optional[torch.Tensor] = None,
        rope_sin: Optional[torch.Tensor] = None,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        """Applies the LongerEncoder with adaptive cross/self attention.

        Args:
            x: (B, L, D), sequence tokens.
            key_padding_mask: (B, L), True indicates padding.
            rope_cos: (1, L, head_dim), RoPE cosine values (length must cover
                original sequence length L).
            rope_sin: (1, L, head_dim), RoPE sine values.

        Returns:
            output: (B, top_k, D), compressed sequence.
            new_key_padding_mask: (B, top_k), updated padding mask.
        """
        B, L, D = x.shape

        if L > self.top_k:
            # === Cross Attention mode (first MultiSeqHyFormerBlock) ===
            # 1. Extract latest top_k tokens as query
            q, new_mask, q_pos_indices = self._gather_top_k(x, key_padding_mask)

            # 2. Pre-LN
            q_normed = self.norm_q(q)
            kv_normed = self.norm_kv(x)

            # 3. Build Q-side RoPE cos/sin by gathering from global cos/sin at top_k positions
            q_rope_cos = None
            q_rope_sin = None
            if rope_cos is not None and rope_sin is not None:
                # rope_cos: (1, L_max, head_dim), q_pos_indices: (B, top_k)
                head_dim = rope_cos.shape[2]
                # Expand to batch dimension
                cos_expanded = rope_cos.expand(B, -1, -1)  # (B, L_max, head_dim)
                sin_expanded = rope_sin.expand(B, -1, -1)
                idx = q_pos_indices.unsqueeze(-1).expand(-1, -1, head_dim)  # (B, top_k, head_dim)
                q_rope_cos = torch.gather(cos_expanded, 1, idx)  # (B, top_k, head_dim)
                q_rope_sin = torch.gather(sin_expanded, 1, idx)

            # 4. Cross Attention (no causal mask since Q and K have different lengths)
            attn_out, _ = self.attn(
                query=q_normed,
                key=kv_normed,
                value=kv_normed,
                key_padding_mask=key_padding_mask,  # Original (B, L) mask
                rope_cos=rope_cos,
                rope_sin=rope_sin,
                q_rope_cos=q_rope_cos,
                q_rope_sin=q_rope_sin,
            )
            out = q + attn_out  # Residual based on q
        else:
            # === Self Attention mode (subsequent MultiSeqHyFormerBlocks) ===
            new_mask = key_padding_mask

            # Pre-LN: keep Q and K/V normalization consistent with cross-attention.
            q_normed = self.norm_q(x)
            kv_normed = self.norm_kv(x)

            # Causal mask
            attn_mask = None
            if self.causal:
                attn_mask = nn.Transformer.generate_square_subsequent_mask(
                    L, device=x.device
                )

            attn_out, _ = self.attn(
                query=q_normed,
                key=kv_normed,
                value=kv_normed,
                key_padding_mask=key_padding_mask,
                attn_mask=attn_mask,
                rope_cos=rope_cos,
                rope_sin=rope_sin,
            )
            out = x + attn_out

        # FFN (Pre-LN + residual)
        residual = out
        out = self.ffn_norm(out)
        out = self.ffn(out)
        out = residual + out

        return out, new_mask


def create_sequence_encoder(
    encoder_type: str,
    d_model: int,
    num_heads: int = 4,
    hidden_mult: int = 4,
    dropout: float = 0.0,
    top_k: int = 50,
    causal: bool = False
) -> nn.Module:
    """Creates a sequence encoder of the specified type.

    Args:
        encoder_type: One of 'swiglu', 'transformer', or 'longer'.
        d_model: Model dimension.
        num_heads: Number of attention heads (used by transformer/longer).
        hidden_mult: FFN expansion multiplier.
        dropout: Dropout rate.
        top_k: Compression length for LongerEncoder (only used by longer).
        causal: Whether to use causal mask in LongerEncoder (only used by
            longer).

    Returns:
        A sequence encoder module.
    """
    if encoder_type == 'swiglu':
        return SwiGLUEncoder(d_model, hidden_mult, dropout)
    elif encoder_type == 'transformer':
        return TransformerEncoder(d_model, num_heads, hidden_mult, dropout)
    elif encoder_type == 'longer':
        return LongerEncoder(d_model, num_heads, top_k, hidden_mult, dropout, causal)
    else:
        raise ValueError(f"Unknown encoder type: {encoder_type}")


# ═══════════════════════════════════════════════════════════════════════════════
# HyFormer Blocks
# ═══════════════════════════════════════════════════════════════════════════════


class MultiSeqHyFormerBlock(nn.Module):
    """Multi-sequence HyFormer block.

    Each of the S sequences independently performs Sequence Evolution and
    Query Decoding, then all Q tokens and shared NS tokens are merged for
    joint Query Boosting.
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        num_queries: int,
        num_ns: int,
        num_sequences: int,
        seq_encoder_type: str = 'swiglu',
        hidden_mult: int = 4,
        dropout: float = 0.0,
        top_k: int = 50,
        causal: bool = False,
        rank_mixer_mode: str = 'full',
        rank_mixer_ffn_type: str = 'shared',
    ) -> None:
        super().__init__()
        self.num_sequences = num_sequences
        self.num_queries = num_queries
        self.num_ns = num_ns

        # Independent sequence encoder per sequence
        self.seq_encoders = nn.ModuleList([
            create_sequence_encoder(
                encoder_type=seq_encoder_type,
                d_model=d_model,
                num_heads=num_heads,
                hidden_mult=hidden_mult,
                dropout=dropout,
                top_k=top_k,
                causal=causal
            )
            for _ in range(num_sequences)
        ])

        # Independent cross-attention per sequence
        self.cross_attns = nn.ModuleList([
            CrossAttention(
                d_model=d_model,
                num_heads=num_heads,
                dropout=dropout,
                ln_mode='pre'
            )
            for _ in range(num_sequences)
        ])

        # RankMixer: input token count = Nq * S + Nns
        n_total = num_queries * num_sequences + num_ns
        self.mixer = RankMixerBlock(
            d_model=d_model,
            n_total=n_total,
            hidden_mult=hidden_mult,
            dropout=dropout,
            mode=rank_mixer_mode,
            ffn_type=rank_mixer_ffn_type,
        )

    def forward(
        self,
        q_tokens_list: list,
        ns_tokens: torch.Tensor,
        seq_tokens_list: list,
        seq_padding_masks: list,
        rope_cos_list: Optional[List[torch.Tensor]] = None,
        rope_sin_list: Optional[List[torch.Tensor]] = None,
    ) -> Tuple[list, torch.Tensor, list, list]:
        """Processes one multi-sequence HyFormer block step.

        Args:
            q_tokens_list: List of (B, Nq, D) tensors, length S.
            ns_tokens: (B, Nns, D)
            seq_tokens_list: List of (B, L_i, D) tensors, length S.
            seq_padding_masks: List of (B, L_i) masks, length S.
            rope_cos_list: List of (1, L_i, head_dim) tensors, length S.
            rope_sin_list: List of (1, L_i, head_dim) tensors, length S.

        Returns:
            A tuple (next_q_list, next_ns, next_seq_list, next_masks), where
            next_q_list is a list of (B, Nq, D) updated query tensors,
            next_ns is (B, Nns, D) updated non-sequence tokens,
            next_seq_list is a list of (B, L_i', D) encoded sequence tensors,
            and next_masks is a list of (B, L_i') updated padding masks.
        """
        S = self.num_sequences
        Nq = self.num_queries

        # 1. Independent Sequence Evolution per sequence
        next_seqs = []
        next_masks = []
        for i in range(S):
            rc = rope_cos_list[i] if rope_cos_list is not None else None
            rs = rope_sin_list[i] if rope_sin_list is not None else None
            result = self.seq_encoders[i](
                seq_tokens_list[i], seq_padding_masks[i],
                rope_cos=rc, rope_sin=rs,
            )
            next_seq_i, mask_i = result
            next_seqs.append(next_seq_i)
            next_masks.append(mask_i)

        # 2. Independent Query Decoding per sequence
        decoded_qs = []
        for i in range(S):
            rc = rope_cos_list[i] if rope_cos_list is not None else None
            rs = rope_sin_list[i] if rope_sin_list is not None else None
            decoded_q_i = self.cross_attns[i](
                q_tokens_list[i], next_seqs[i], next_masks[i],
                rope_cos=rc, rope_sin=rs,
            )
            decoded_qs.append(decoded_q_i)

        # 3. Token Fusion: concatenate all decoded_q + ns_tokens
        combined = torch.cat(decoded_qs + [ns_tokens], dim=1)  # (B, Nq*S + Nns, D)

        # 4. Query Boosting
        boosted = self.mixer(combined)  # (B, Nq*S + Nns, D)

        # 5. Split back into per-sequence Q and NS
        next_q_list = []
        offset = 0
        for i in range(S):
            next_q_list.append(boosted[:, offset:offset + Nq, :])
            offset += Nq
        next_ns = boosted[:, offset:, :]

        return next_q_list, next_ns, next_seqs, next_masks


# ═══════════════════════════════════════════════════════════════════════════════
# PCVRHyFormer Main Model
# ═══════════════════════════════════════════════════════════════════════════════


class AlignedIntDensePairTokenizer(nn.Module):
    """Build dense-like user tokens from fids with aligned int and dense values."""

    def __init__(
        self,
        pair_fids,
        user_int_feature_ids: List[int],
        user_int_feature_specs: List[Tuple[int, int, int]],
        user_dense_feature_ids: List[int],
        user_dense_feature_dims: List[int],
        emb_dim: int,
        d_model: int,
        num_pair_tokens: int = 4,
        feature_semantics_version: int = FEATURE_SEMANTICS_LEGACY,
        log_fids: Optional[Union[str, List[int]]] = None,
        legacy_fids: Optional[set] = None,
    ) -> None:
        super().__init__()
        self.pair_fids = _parse_feat_ids(pair_fids)
        self.emb_dim = int(emb_dim)
        self.d_model = int(d_model)
        self.num_pair_tokens = int(num_pair_tokens)
        self.feature_semantics_version = _validate_feature_semantics_version(
            feature_semantics_version
        )
        self.log_fids = set(_parse_feat_ids(log_fids))
        self.legacy_fids = set(legacy_fids or set())
        if self.num_pair_tokens <= 0:
            raise ValueError("num_pair_tokens must be positive")
        if not self.pair_fids:
            raise ValueError("AlignedIntDensePairTokenizer requires non-empty pair_fids")

        int_by_fid = {
            int(fid): spec
            for fid, spec in zip(user_int_feature_ids, user_int_feature_specs)
        }
        dense_dim_by_fid = {
            int(fid): int(dim)
            for fid, dim in zip(user_dense_feature_ids, user_dense_feature_dims)
        }

        self.pair_specs: List[Tuple[int, int, int, int]] = []
        offset = 0
        embs = []
        for fid in self.pair_fids:
            if fid not in int_by_fid:
                raise ValueError(f"aligned pair fid={fid} is missing from user_int schema")
            if fid not in dense_dim_by_fid:
                raise ValueError(f"aligned pair fid={fid} is missing from user_dense schema")
            vocab_size, _full_offset, int_len = int_by_fid[fid]
            dense_len = dense_dim_by_fid[fid]
            if int(int_len) != int(dense_len):
                raise ValueError(
                    f"aligned pair fid={fid} has mismatched int/dense dims: "
                    f"{int_len} vs {dense_len}"
                )
            self.pair_specs.append((fid, int(vocab_size), offset, int(int_len)))
            offset += int(int_len)
            embs.append(_build_sparse_emb(
                int(vocab_size), self.emb_dim, 0, self.feature_semantics_version
            ))

        self.total_pair_dim = offset
        self.embs = nn.ModuleList([emb for emb in embs if emb is not None])
        self._emb_index = []
        real_idx = 0
        for emb in embs:
            if emb is None:
                self._emb_index.append(-1)
            else:
                self._emb_index.append(real_idx)
                real_idx += 1

        dense_hidden = max(self.emb_dim, 16)
        dense_input_dim = 1 if self.feature_semantics_version == FEATURE_SEMANTICS_LEGACY else 2
        self.dense_modulators = nn.ModuleList([
            nn.Sequential(
                nn.Linear(dense_input_dim, dense_hidden),
                nn.SiLU(),
                nn.Linear(dense_hidden, 2 * self.emb_dim),
            )
            for _ in self.pair_specs
        ])
        self.fid_proj = nn.Sequential(
            nn.Linear(self.emb_dim, self.d_model),
            nn.LayerNorm(self.d_model),
            nn.SiLU(),
        )
        attn_heads = 4 if self.d_model % 4 == 0 else 1
        self.query_slots = nn.Parameter(torch.empty(self.num_pair_tokens, self.d_model))
        self.pool_attn = nn.MultiheadAttention(
            self.d_model,
            attn_heads,
            dropout=0.0,
            batch_first=True,
        )
        self.pool_norm = nn.LayerNorm(self.d_model)
        nn.init.xavier_normal_(self.query_slots)

        logging.info(
            "AlignedIntDensePairTokenizer: pair_fids=%s, total_pair_dim=%s, "
            "num_pair_tokens=%s, d_model=%s, dense_input_dim=%s",
            self.pair_fids,
            self.total_pair_dim,
            self.num_pair_tokens,
            self.d_model,
            dense_input_dim,
        )

    def forward(
        self,
        int_feats: torch.Tensor,
        dense_feats: torch.Tensor,
        dense_missing_mask: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        if int_feats.shape[1] != self.total_pair_dim:
            raise ValueError(
                f"aligned_pair_int_feats dim={int_feats.shape[1]} does not match "
                f"expected {self.total_pair_dim}"
            )
        if dense_feats.shape[1] != self.total_pair_dim:
            raise ValueError(
                f"aligned_pair_dense_feats dim={dense_feats.shape[1]} does not match "
                f"expected {self.total_pair_dim}"
            )
        if self.feature_semantics_version == FEATURE_SEMANTICS_DISTINCT:
            if dense_missing_mask is None:
                raise ValueError(
                    "feature_semantics_version=2 requires aligned_pair_dense_missing_mask"
                )
            if dense_missing_mask.shape != dense_feats.shape:
                raise ValueError(
                    "aligned_pair_dense_missing_mask shape must match "
                    "aligned_pair_dense_feats"
                )

        fid_vectors = []
        B = int_feats.shape[0]
        for i, (fid, _vocab_size, offset, length) in enumerate(self.pair_specs):
            vals = int_feats[:, offset:offset + length].long()
            dense = dense_feats[:, offset:offset + length].float()
            missing = (
                dense_missing_mask[:, offset:offset + length].float()
                if dense_missing_mask is not None else None
            )
            emb_real_idx = self._emb_index[i]
            if emb_real_idx == -1:
                id_emb = dense.new_zeros(B, length, self.emb_dim)
            else:
                id_emb = self.embs[emb_real_idx](vals)

            dense_value = dense
            if self.feature_semantics_version == FEATURE_SEMANTICS_LEGACY or fid in self.log_fids:
                dense_value = torch.sign(dense_value) * torch.log1p(torch.abs(dense_value))
            if self.feature_semantics_version == FEATURE_SEMANTICS_DISTINCT:
                dense_in = torch.stack([dense_value, missing], dim=-1)
            else:
                dense_in = dense_value.unsqueeze(-1)
            scale_shift = self.dense_modulators[i](dense_in)
            scale, shift = scale_shift.chunk(2, dim=-1)
            modulated = id_emb * (1.0 + torch.tanh(scale)) + shift

            mask = (vals != 0).float().unsqueeze(-1)
            denom = mask.sum(dim=1).clamp(min=1.0)
            fid_vectors.append((modulated * mask).sum(dim=1) / denom)

        fid_tokens = self.fid_proj(torch.stack(fid_vectors, dim=1))
        slots = self.query_slots.unsqueeze(0).expand(B, -1, -1)
        pooled, _ = self.pool_attn(slots, fid_tokens, fid_tokens, need_weights=False)
        return self.pool_norm(slots + pooled)


class GroupNSTokenizer(nn.Module):
    """NS tokenizer used by ns_tokenizer_type='group'.

    Groups discrete features by fid, applies shared embedding with mean
    pooling per multi-valued feature, then projects each group to a single
    NS token (one token per group).
    """

    def __init__(self, feature_specs: List[Tuple[int, int, int]],
                 groups: List[List[int]], emb_dim: int, d_model: int,
                 emb_skip_threshold: int = 0,
                 feature_semantics_version: int = FEATURE_SEMANTICS_LEGACY) -> None:
        super().__init__()
        self.feature_specs = feature_specs
        self.groups = groups
        self.emb_dim = emb_dim
        self.emb_skip_threshold = emb_skip_threshold
        self.feature_semantics_version = _validate_feature_semantics_version(
            feature_semantics_version
        )

        used_fid_indices = {int(fid_idx) for group in groups for fid_idx in group}

        # One embedding table per grouped fid. High-cardinality fids use
        # QRHashEmbed; None means unreferenced by this group set or vs<=0.
        embs = []
        for fid_idx, (vs, offset, length) in enumerate(feature_specs):
            if fid_idx in used_fid_indices:
                embs.append(_new_feature_embedding(
                    vs, emb_dim, emb_skip_threshold, self.feature_semantics_version
                ))
            else:
                embs.append(None)
        self.embs = nn.ModuleList([e for e in embs if e is not None])
        # Map from fid index to position in self.embs; -1 means unused here or invalid vocab.
        self._emb_index = []
        real_idx = 0
        for e in embs:
            if e is not None:
                self._emb_index.append(real_idx)
                real_idx += 1
            else:
                self._emb_index.append(-1)

        # Per-group projection: num_fids_in_group * emb_dim -> d_model (with LayerNorm)
        self.group_projs = nn.ModuleList([
            nn.Sequential(
                nn.Linear(len(group) * emb_dim, d_model),
                nn.LayerNorm(d_model),
            )
            for group in groups
        ])

    def forward(self, int_feats: torch.Tensor) -> torch.Tensor:
        """Embeds and projects grouped discrete features into NS tokens.

        Args:
            int_feats: (B, total_int_dim), concatenated integer features.

        Returns:
            Tokens of shape (B, num_groups, D).
        """
        tokens = []
        for group, proj in zip(self.groups, self.group_projs):
            fid_embs = []
            for fid_idx in group:
                vs, offset, length = self.feature_specs[fid_idx]
                emb_real_idx = self._emb_index[fid_idx]
                if emb_real_idx == -1:
                    # Unused by this tokenizer or invalid-vocab feature.
                    fid_emb = int_feats.new_zeros(int_feats.shape[0], self.emb_dim)
                else:
                    emb_layer = self.embs[emb_real_idx]
                    if length == 1:
                        # Single-value feature: direct lookup
                        fid_emb = emb_layer(int_feats[:, offset].long())  # (B, emb_dim)
                    else:
                        # Multi-value feature: lookup then mean pooling (ignoring padding=0)
                        vals = int_feats[:, offset:offset + length].long()  # (B, length)
                        emb_all = emb_layer(vals)  # (B, length, emb_dim)
                        mask = (vals != 0).float().unsqueeze(-1)  # (B, length, 1)
                        count = mask.sum(dim=1).clamp(min=1)  # (B, 1)
                        fid_emb = (emb_all * mask).sum(dim=1) / count  # (B, emb_dim)
                fid_embs.append(fid_emb)
            cat_emb = torch.cat(fid_embs, dim=-1)  # (B, num_fids*emb_dim)
            tokens.append(F.silu(proj(cat_emb)).unsqueeze(1))  # (B, 1, D)
        return torch.cat(tokens, dim=1)  # (B, num_groups, D)


class RankMixerNSTokenizer(nn.Module):
    """NS Tokenizer following the RankMixer paper's approach.

    All group embedding vectors are concatenated into a single long vector,
    then equally split into num_ns_tokens segments, each projected to d_model.
    This allows num_ns_tokens to be chosen freely (independent of group count).
    """

    @staticmethod
    def _parse_req_time_parts(use_req_time: bool, req_time_parts: str) -> tuple:
        if not use_req_time:
            return tuple()
        text = (req_time_parts or '').strip().lower()
        if not text or text == 'none':
            return tuple()
        allowed = {'hod', 'dow', 'weekend'}
        out = []
        for part in text.split(','):
            part = part.strip()
            if not part:
                continue
            if part not in allowed:
                raise ValueError(f"Invalid req_time_parts token: {part!r}")
            if part not in out:
                out.append(part)
        return tuple(out)

    def __init__(
        self,
        feature_specs: List[Tuple[int, int, int]],
        groups: List[List[int]],
        emb_dim: int,
        d_model: int,
        num_ns_tokens: int,
        emb_skip_threshold: int = 0,
        use_req_time: bool = False,
        req_time_parts: str = 'hod,dow,weekend',
        feature_semantics_version: int = FEATURE_SEMANTICS_LEGACY,
        user_int_feature_ids: Optional[List[int]] = None,
        legacy_fids: Optional[set] = None,
    ) -> None:
        """Initializes RankMixerNSTokenizer.

        Args:
            feature_specs: [(vocab_size, offset, length), ...] per feature.
            groups: List of feature index groups (defines semantic ordering).
            emb_dim: Embedding dimension per feature.
            d_model: Output token dimension.
            num_ns_tokens: Number of NS tokens to produce (T segments).
            emb_skip_threshold: vocab sizes above this use QRHashEmbed.
            user_int_feature_ids: list of fids in same order as feature_specs.
            legacy_fids: set of fids to use legacy encoding (V+2) instead of distinct (V+3).
        """
        super().__init__()
        self.feature_specs = feature_specs
        self.groups = groups
        self.emb_dim = emb_dim
        self.num_ns_tokens = num_ns_tokens
        self.emb_skip_threshold = emb_skip_threshold
        self.feature_semantics_version = _validate_feature_semantics_version(
            feature_semantics_version
        )
        self.legacy_fids = set(legacy_fids or set())

        used_fid_indices = {int(fid_idx) for group in groups for fid_idx in group}

        # One embedding table per grouped fid. High-cardinality fids use
        # QRHashEmbed; None is only for unreferenced specs or missing vocab info.
        embs = []
        for fid_idx, (vs, offset, length) in enumerate(feature_specs):
            if fid_idx in used_fid_indices:
                actual_fid = user_int_feature_ids[fid_idx] if user_int_feature_ids else 0
                fid_version = FEATURE_SEMANTICS_LEGACY if actual_fid in self.legacy_fids else self.feature_semantics_version
                embs.append(_build_sparse_emb(
                    vs, emb_dim, emb_skip_threshold, fid_version
                ))
            else:
                embs.append(None)
        self.embs = nn.ModuleList([e for e in embs if e is not None])
        # Map from fid index to position in self.embs; -1 means unused here or invalid vocab.
        self._emb_index = []
        real_idx = 0
        for e in embs:
            if e is not None:
                self._emb_index.append(real_idx)
                real_idx += 1
            else:
                self._emb_index.append(-1)

        self.req_time_parts = self._parse_req_time_parts(use_req_time, req_time_parts)
        if 'hod' in self.req_time_parts:
            self.req_hod_emb = nn.Embedding(25, emb_dim, padding_idx=0)
        if 'dow' in self.req_time_parts:
            self.req_dow_emb = nn.Embedding(8, emb_dim, padding_idx=0)
        if 'weekend' in self.req_time_parts:
            self.req_weekend_emb = nn.Embedding(3, emb_dim, padding_idx=0)

        # Compute total embedding dim: sum of grouped fids plus request-time parts.
        total_num_fids = sum(len(g) for g in groups)
        total_emb_dim = (total_num_fids + len(self.req_time_parts)) * emb_dim

        # Pad total_emb_dim to be divisible by num_ns_tokens
        self.chunk_dim = math.ceil(total_emb_dim / num_ns_tokens)
        self.padded_total_dim = self.chunk_dim * num_ns_tokens
        self._pad_size = self.padded_total_dim - total_emb_dim

        # Per-chunk projection: chunk_dim -> d_model with LayerNorm
        self.token_projs = nn.ModuleList([
            nn.Sequential(
                nn.Linear(self.chunk_dim, d_model),
                nn.LayerNorm(d_model),
            )
            for _ in range(num_ns_tokens)
        ])

        logging.info(
            f"RankMixerNSTokenizer: {total_num_fids} fids"
            f"{'+' + ','.join(self.req_time_parts) if self.req_time_parts else ''}, "
            f"total_emb_dim={total_emb_dim}, chunk_dim={self.chunk_dim}, "
            f"num_ns_tokens={num_ns_tokens}, pad={self._pad_size}"
        )

    def forward(
        self,
        int_feats: torch.Tensor,
        req_hod: Optional[torch.Tensor] = None,
        req_dow: Optional[torch.Tensor] = None,
        req_weekend: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """Embeds all features, concatenates, splits, and projects.

        Args:
            int_feats: (B, total_int_dim) concatenated integer features.

        Returns:
            (B, num_ns_tokens, d_model) tensor.
        """
        # 1. Embed all fids in group order → flat cat
        all_embs = []
        for group in self.groups:
            for fid_idx in group:
                vs, offset, length = self.feature_specs[fid_idx]
                emb_real_idx = self._emb_index[fid_idx]
                if emb_real_idx == -1:
                    fid_emb = int_feats.new_zeros(int_feats.shape[0], self.emb_dim)
                else:
                    emb_layer = self.embs[emb_real_idx]
                    if length == 1:
                        fid_emb = emb_layer(int_feats[:, offset].long())
                    else:
                        vals = int_feats[:, offset:offset + length].long()
                        emb_all = emb_layer(vals)
                        mask = (vals != 0).float().unsqueeze(-1)
                        count = mask.sum(dim=1).clamp(min=1)
                        fid_emb = (emb_all * mask).sum(dim=1) / count
                all_embs.append(fid_emb)

        if 'hod' in self.req_time_parts:
            if req_hod is None:
                raise ValueError("req_time_parts includes 'hod' but req_hod is None")
            all_embs.append(self.req_hod_emb(req_hod.long()))
        if 'dow' in self.req_time_parts:
            if req_dow is None:
                raise ValueError("req_time_parts includes 'dow' but req_dow is None")
            all_embs.append(self.req_dow_emb(req_dow.long()))
        if 'weekend' in self.req_time_parts:
            if req_weekend is None:
                raise ValueError("req_time_parts includes 'weekend' but req_weekend is None")
            all_embs.append(self.req_weekend_emb(req_weekend.long()))

        cat_emb = torch.cat(all_embs, dim=-1)  # (B, total_emb_dim)

        # 2. Pad if needed
        if self._pad_size > 0:
            cat_emb = F.pad(cat_emb, (0, self._pad_size))  # (B, padded_total_dim)

        # 3. Split into num_ns_tokens chunks and project each
        chunks = cat_emb.split(self.chunk_dim, dim=-1)  # list of (B, chunk_dim)
        tokens = []
        for chunk, proj in zip(chunks, self.token_projs):
            tokens.append(F.silu(proj(chunk)).unsqueeze(1))  # (B, 1, d_model)

        return torch.cat(tokens, dim=1)  # (B, num_ns_tokens, d_model)


class DenseGroupTokenizer(nn.Module):
    """Project dense fid groups to dense tokens or a weighted branch sum.

    The dense tensor is expected to contain raw dense values followed by one
    missing indicator per fid.
    """

    def __init__(
        self,
        dense_feature_ids: List[int],
        dense_feature_dims: List[int],
        d_model: int,
        groups: Union[str, List[List[int]]],
        output_mode: str = 'tokens',
        log_fids: Optional[Union[str, List[int]]] = None,
        input_order: str = 'values_then_indicators',
        log_prefix: str = 'DenseGroupTokenizer',
    ) -> None:
        super().__init__()
        if output_mode not in ('tokens', 'weighted_sum'):
            raise ValueError(f"Unknown dense output_mode: {output_mode}")
        if input_order not in ('values_then_indicators', 'interleaved'):
            raise ValueError(f"Unknown dense input_order: {input_order}")

        parsed_groups = _parse_dense_token_groups(groups)
        if not parsed_groups:
            raise ValueError("DenseGroupTokenizer requires at least one dense group")

        value_base_dim = sum(int(d) for d in dense_feature_dims)
        specs = {}
        offset = 0
        for idx, (fid, dim) in enumerate(zip(dense_feature_ids, dense_feature_dims)):
            specs[int(fid)] = (offset, int(dim), value_base_dim + idx)
            offset += int(dim)

        self.output_mode = output_mode
        self.input_order = input_order
        self.log_fids = set(_parse_feat_ids(log_fids))
        unknown_log_fids = self.log_fids - set(specs.keys())
        if unknown_log_fids:
            raise ValueError(f"log_fids not present in dense features: {sorted(unknown_log_fids)}")

        self.groups = parsed_groups
        self.group_specs: List[List[Tuple[int, int, int, int]]] = []
        self.branch_projs = nn.ModuleList()
        for group in self.groups:
            unknown = set(group) - set(specs.keys())
            if unknown:
                raise ValueError(f"Dense token group references unknown fids: {sorted(unknown)}")
            group_specs = [(fid, specs[fid][0], specs[fid][1], specs[fid][2]) for fid in group]
            self.group_specs.append(group_specs)
            group_dim = sum(dim for _fid, _offset, dim, _indicator in group_specs)
            group_dim += len(group_specs)
            self.branch_projs.append(_build_proj(group_dim, d_model))

        self.num_tokens = len(self.group_specs)
        if self.output_mode == 'weighted_sum':
            self.branch_weights = nn.Parameter(torch.zeros(len(self.branch_projs)))

        log_msg = "%s: output_mode=%s, groups=%s, num_groups=%s"
        log_args = (log_prefix, self.output_mode, self.groups, self.num_tokens)
        if self.output_mode == 'weighted_sum':
            log_msg += ", input_order=%s"
            log_args = (*log_args, self.input_order)
        logging.info(
            log_msg,
            *log_args,
        )

    def _select_group_input(
        self,
        x: torch.Tensor,
        group_specs: List[Tuple[int, int, int, int]],
    ) -> torch.Tensor:
        value_parts = []
        indicator_parts = []
        interleaved_parts = []
        for fid, value_offset, dim, indicator_offset in group_specs:
            value = x[:, value_offset:value_offset + dim]
            if fid in self.log_fids:
                value = torch.sign(value) * torch.log1p(torch.abs(value))
            indicator = x[:, indicator_offset:indicator_offset + 1]
            if self.input_order == 'interleaved':
                interleaved_parts.extend([value, indicator])
            else:
                value_parts.append(value)
                indicator_parts.append(indicator)
        if self.input_order == 'interleaved':
            return torch.cat(interleaved_parts, dim=-1)
        return torch.cat(value_parts + indicator_parts, dim=-1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        branch_outputs = [
            proj(self._select_group_input(x, group_specs))
            for proj, group_specs in zip(self.branch_projs, self.group_specs)
        ]

        if self.output_mode == 'tokens':
            return torch.stack(branch_outputs, dim=1)

        weights = torch.softmax(self.branch_weights, dim=0)
        return sum(w * branch for w, branch in zip(weights.unbind(), branch_outputs)).unsqueeze(1)


class LearnedQuerySegmentPool(nn.Module):
    """Collapse a fixed semantic segment set with a learned attention query."""

    def __init__(self, d_model: int, segment_count: int) -> None:
        super().__init__()
        if d_model % 4 != 0:
            raise ValueError("LearnedQuerySegmentPool requires d_model divisible by 4")
        self.segment_count = int(segment_count)
        self.pool_query = nn.Parameter(torch.zeros(1, 1, d_model))
        self.segment_embedding = nn.Parameter(
            torch.zeros(1, self.segment_count, d_model)
        )
        self.segment_attention = nn.MultiheadAttention(
            embed_dim=d_model,
            num_heads=4,
            dropout=0.0,
            batch_first=True,
        )
        self.output_norm = nn.LayerNorm(d_model)
        nn.init.normal_(self.pool_query, std=0.02)
        nn.init.normal_(self.segment_embedding, std=0.02)

    def forward(self, segment_tokens: torch.Tensor) -> torch.Tensor:
        if segment_tokens.ndim != 3 or segment_tokens.shape[1] != self.segment_count:
            raise ValueError(
                f"Expected [B,{self.segment_count},D] segment tokens, "
                f"got {tuple(segment_tokens.shape)}"
            )
        positioned_tokens = segment_tokens + self.segment_embedding
        query = self.pool_query.expand(segment_tokens.shape[0], -1, -1)
        pooled, _ = self.segment_attention(
            query,
            positioned_tokens,
            positioned_tokens,
            need_weights=False,
        )
        return self.output_norm(query + pooled)


def _build_dense_feature_layout(
    dense_feature_ids: List[int],
    dense_feature_dims: List[int],
) -> Tuple[Dict[int, Tuple[int, int, int]], int]:
    """Map fid to value offset/dim/missing-indicator offset."""
    value_width = sum(int(dim) for dim in dense_feature_dims)
    layout: Dict[int, Tuple[int, int, int]] = {}
    value_offset = 0
    for feature_index, (fid, dim) in enumerate(
        zip(dense_feature_ids, dense_feature_dims)
    ):
        layout[int(fid)] = (
            value_offset,
            int(dim),
            value_width + feature_index,
        )
        value_offset += int(dim)
    return layout, value_width + len(dense_feature_ids)


class StructuredUserDenseEncoder(nn.Module):
    """Semantic encoders for user dense fids 87, 130 and 131."""

    def __init__(
        self,
        dense_feature_ids: List[int],
        dense_feature_dims: List[int],
        d_model: int,
        use_fid87_token_residual: bool = False,
    ) -> None:
        super().__init__()
        self.feature_layout, self.minimum_input_width = _build_dense_feature_layout(
            dense_feature_ids,
            dense_feature_dims,
        )
        expected_dims = {87: 320, 130: 263, 131: 258}
        for fid, expected_dim in expected_dims.items():
            if fid not in self.feature_layout:
                raise ValueError(f"Structured user dense requires fid {fid}")
            actual_dim = self.feature_layout[fid][1]
            if actual_dim != expected_dim:
                raise ValueError(
                    f"Structured user dense fid {fid} requires dim={expected_dim}, "
                    f"got {actual_dim}"
                )

        self.user87_block_projection = _build_proj(33, d_model)
        self.user87_pool = LearnedQuerySegmentPool(d_model, segment_count=10)

        self.user130_header_projection = _build_proj(4, d_model)
        self.user130_vector_norm = nn.LayerNorm(256)
        self.user130_vector_projection = _build_proj(257, d_model)
        self.user130_stats_projection = _build_proj(5, d_model)
        self.user130_pool = LearnedQuerySegmentPool(d_model, segment_count=3)

        self.user131_vector_norm = nn.LayerNorm(256)
        self.user131_vector_projection = _build_proj(257, d_model)
        self.user131_stat_projection = _build_proj(2, d_model)
        self.user131_pool = LearnedQuerySegmentPool(d_model, segment_count=2)

        self.user_fid_embedding = nn.Parameter(torch.zeros(1, 2, d_model))
        nn.init.normal_(self.user_fid_embedding, std=0.02)
        self.user130_131_pool = LearnedQuerySegmentPool(d_model, segment_count=2)
        self.use_fid87_token_residual = use_fid87_token_residual
        self.num_tokens = 2

    def _feature_input(
        self,
        dense_input: torch.Tensor,
        fid: int,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        if dense_input.shape[1] < self.minimum_input_width:
            raise ValueError(
                f"Structured user dense requires at least {self.minimum_input_width} "
                f"input columns, got {dense_input.shape[1]}"
            )
        value_offset, dim, indicator_offset = self.feature_layout[fid]
        return (
            dense_input[:, value_offset:value_offset + dim],
            dense_input[:, indicator_offset:indicator_offset + 1],
        )

    def _encode_user87(self, dense_input: torch.Tensor) -> torch.Tensor:
        values, missing = self._feature_input(dense_input, 87)
        blocks = values.reshape(values.shape[0], 10, 32)
        block_missing = missing.unsqueeze(1).expand(-1, 10, -1)
        tokens = self.user87_block_projection(
            torch.cat([blocks, block_missing], dim=-1)
        )
        return self.user87_pool(tokens)

    def _encode_user130(self, dense_input: torch.Tensor) -> torch.Tensor:
        values, missing = self._feature_input(dense_input, 130)
        header = self.user130_header_projection(
            torch.cat([values[:, :3], missing], dim=-1)
        )
        vector = self.user130_vector_norm(values[:, 3:259])
        vector = self.user130_vector_projection(
            torch.cat([vector, missing], dim=-1)
        )
        # Exact V1 deliberately keeps these four statistics in raw scale.
        statistics = self.user130_stats_projection(
            torch.cat([values[:, 259:263], missing], dim=-1)
        )
        return self.user130_pool(torch.stack([header, vector, statistics], dim=1))

    def _encode_user131(self, dense_input: torch.Tensor) -> torch.Tensor:
        values, missing = self._feature_input(dense_input, 131)
        vector = self.user131_vector_norm(values[:, :256])
        vector = self.user131_vector_projection(
            torch.cat([vector, missing], dim=-1)
        )
        statistic = torch.log1p(torch.clamp(values[:, 256:257], min=0))
        statistic = self.user131_stat_projection(
            torch.cat([statistic, missing], dim=-1)
        )
        # values[:, 257:258] is an audited zero padding slot.
        return self.user131_pool(torch.stack([vector, statistic], dim=1))

    def forward(self, dense_input: torch.Tensor) -> torch.Tensor:
        user87_token = self._encode_user87(dense_input)
        user130_131_tokens = torch.cat(
            [
                self._encode_user130(dense_input),
                self._encode_user131(dense_input),
            ],
            dim=1,
        )
        user130_131_token = self.user130_131_pool(
            user130_131_tokens + self.user_fid_embedding
        )
        if self.use_fid87_token_residual:
            user130_131_token = user130_131_token + user87_token
        return torch.cat([user87_token, user130_131_token], dim=1)


class StructuredItemDense128Encoder(nn.Module):
    """Encode the nine semantic segments carried by item dense fid 128."""

    def __init__(
        self,
        dense_feature_ids: List[int],
        dense_feature_dims: List[int],
        d_model: int,
    ) -> None:
        super().__init__()
        self.feature_layout, self.minimum_input_width = _build_dense_feature_layout(
            dense_feature_ids,
            dense_feature_dims,
        )
        if 128 not in self.feature_layout:
            raise ValueError("Structured item dense requires fid 128")
        if self.feature_layout[128][1] != 256:
            raise ValueError(
                "Structured item dense fid 128 requires dim=256, "
                f"got {self.feature_layout[128][1]}"
            )

        self.vector96_projection = _build_proj(97, d_model)
        self.vector16_projection = _build_proj(17, d_model)
        self.vector8_projection = _build_proj(9, d_model)
        self.vector64_projection = _build_proj(65, d_model)
        self.gate_projection = _build_proj(12, d_model)
        self.segment_pool = LearnedQuerySegmentPool(d_model, segment_count=9)
        self.num_tokens = 1

    def forward(self, dense_input: torch.Tensor) -> torch.Tensor:
        if dense_input.shape[1] < self.minimum_input_width:
            raise ValueError(
                f"Structured item dense requires at least {self.minimum_input_width} "
                f"input columns, got {dense_input.shape[1]}"
            )
        value_offset, dim, indicator_offset = self.feature_layout[128]
        values = dense_input[:, value_offset:value_offset + dim]
        missing = dense_input[:, indicator_offset:indicator_offset + 1]

        vector96 = self.vector96_projection(
            torch.cat([values[:, :96], missing], dim=-1)
        ).unsqueeze(1)
        vectors16 = values[:, 96:160].reshape(values.shape[0], 4, 16)
        missing16 = missing.unsqueeze(1).expand(-1, 4, -1)
        vectors16 = self.vector16_projection(
            torch.cat([vectors16, missing16], dim=-1)
        )
        vectors8 = values[:, 160:176].reshape(values.shape[0], 2, 8)
        missing8 = missing.unsqueeze(1).expand(-1, 2, -1)
        vectors8 = self.vector8_projection(
            torch.cat([vectors8, missing8], dim=-1)
        )
        vector64 = self.vector64_projection(
            torch.cat([values[:, 176:240], missing], dim=-1)
        ).unsqueeze(1)
        gates = self.gate_projection(
            torch.cat([values[:, 240:251], missing], dim=-1)
        ).unsqueeze(1)
        # values[:, 251:256] is an audited constant-0.5 padding suffix.
        return self.segment_pool(
            torch.cat([vector96, vectors16, vectors8, vector64, gates], dim=1)
        )


def _make_ue_split_groups(
    dense_feature_ids: List[int],
    split_fids: Optional[Union[str, List[int]]],
) -> List[List[int]]:
    feature_ids = [int(fid) for fid in dense_feature_ids]
    available = set(feature_ids)
    split_groups = []
    split_set = set()
    for fid in _parse_feat_ids(split_fids):
        if fid in available:
            split_groups.append([fid])
            split_set.add(fid)
    other_group = [fid for fid in feature_ids if fid not in split_set]
    if other_group:
        split_groups.append(other_group)
    return split_groups


class BranchFeatTokenizer(DenseGroupTokenizer):
    """Backwards-compatible wrapper around DenseGroupTokenizer."""

    def __init__(
        self,
        user_dense_feature_ids: List[int],
        user_dense_feature_dims: List[int],
        d_model: int,
        split_fids: Optional[Union[str, List[int]]] = '61,87',
    ) -> None:
        super().__init__(
            dense_feature_ids=user_dense_feature_ids,
            dense_feature_dims=user_dense_feature_dims,
            d_model=d_model,
            groups=_make_ue_split_groups(user_dense_feature_ids, split_fids),
            output_mode='weighted_sum',
            input_order='interleaved',
            log_prefix='BranchFeatTokenizer',
        )


class SeqNSDINFusion(nn.Module):
    """Time-aware sequence-side DIN over NS context tokens."""

    def __init__(
        self,
        d_model: int,
        hidden_mult: int = 2,
        dropout: float = 0.0,
        context: str = "item",
        domains: str = "all",
        chunk_size: int = 32,
    ) -> None:
        super().__init__()
        if context not in {"item", "user", "all"}:
            raise ValueError(
                "seq_ns_din_context must be one of 'item', 'user', 'all', "
                f"got {context!r}"
            )
        if chunk_size <= 0:
            raise ValueError(f"seq_ns_din_chunk_size must be positive, got {chunk_size}")

        self.context = context
        self.chunk_size = int(chunk_size)
        domain_text = (domains or "all").strip()
        if domain_text.lower() == "all":
            self.enabled_domains = None
        else:
            parsed_domains = [d.strip() for d in domain_text.split(",") if d.strip()]
            if not parsed_domains:
                raise ValueError(
                    "seq_ns_din_domains must be 'all' or a comma-separated domain list"
                )
            self.enabled_domains = set(parsed_domains)

        hidden_dim = int(hidden_mult) * int(d_model)
        self.score_mlp = nn.Sequential(
            nn.Linear(4 * d_model, hidden_dim),
            nn.SiLU(),
            nn.Linear(hidden_dim, 1),
        )
        self.fuse_mlp = nn.Sequential(
            nn.Linear(4 * d_model, hidden_dim),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim, d_model),
        )
        self.dropout = nn.Dropout(dropout)
        self.norm = nn.LayerNorm(d_model)

    def _select_context(
        self,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
        ns_tokens: torch.Tensor,
    ) -> torch.Tensor:
        if self.context == "item":
            return item_tokens
        if self.context == "user":
            return user_tokens
        return ns_tokens

    def _domain_enabled(self, domain: str) -> bool:
        return self.enabled_domains is None or domain in self.enabled_domains

    def forward(
        self,
        seq_tokens_list: List[torch.Tensor],
        seq_padding_masks: List[torch.Tensor],
        seq_domains: List[str],
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
        ns_tokens: torch.Tensor,
    ) -> List[torch.Tensor]:
        if len(seq_tokens_list) != len(seq_padding_masks) or len(seq_tokens_list) != len(seq_domains):
            raise ValueError(
                "seq_tokens_list, seq_padding_masks, and seq_domains must have the same length"
            )

        ctx = self._select_context(user_tokens, item_tokens, ns_tokens)
        if ctx.shape[1] <= 0:
            raise ValueError(f"SeqNSDINFusion context={self.context!r} has no tokens")

        fused_list = []
        for seq, pad_mask, domain in zip(seq_tokens_list, seq_padding_masks, seq_domains):
            if not self._domain_enabled(domain):
                fused_list.append(seq)
                continue

            chunks = []
            for start in range(0, seq.shape[1], self.chunk_size):
                end = min(start + self.chunk_size, seq.shape[1])
                seq_chunk = seq[:, start:end, :]
                mask_chunk = pad_mask[:, start:end]
                chunk_len = seq_chunk.shape[1]
                ctx_len = ctx.shape[1]

                seq_expand = seq_chunk.unsqueeze(2).expand(-1, -1, ctx_len, -1)
                ctx_expand = ctx.unsqueeze(1).expand(-1, chunk_len, -1, -1)
                score_pair = torch.cat(
                    [
                        seq_expand,
                        ctx_expand,
                        seq_expand * ctx_expand,
                        torch.abs(seq_expand - ctx_expand),
                    ],
                    dim=-1,
                )
                score = self.score_mlp(score_pair).squeeze(-1)
                alpha = torch.softmax(score, dim=-1)
                ctx_target = torch.matmul(alpha, ctx)

                fuse_pair = torch.cat(
                    [
                        seq_chunk,
                        ctx_target,
                        seq_chunk * ctx_target,
                        torch.abs(seq_chunk - ctx_target),
                    ],
                    dim=-1,
                )
                delta = self.fuse_mlp(fuse_pair)
                out = self.norm(seq_chunk + self.dropout(delta))
                out = torch.where(mask_chunk.unsqueeze(-1), seq_chunk, out)
                chunks.append(out)

            fused_list.append(torch.cat(chunks, dim=1))

        return fused_list


# ═══════════════════════════════════════════════════════════════════════════════
# UniToken Memory-Mixer: Unified scalable ranking backbone
# ═══════════════════════════════════════════════════════════════════════════════

# Token type IDs for type embedding
TOKEN_TYPE_USER = 0
TOKEN_TYPE_ITEM = 1
TOKEN_TYPE_CONTEXT = 2
TOKEN_TYPE_SEQ_A = 3
TOKEN_TYPE_SEQ_B = 4
TOKEN_TYPE_SEQ_C = 5
TOKEN_TYPE_SEQ_D = 6
TOKEN_TYPE_MEMORY = 7
TOKEN_TYPE_DUAL_Q = 8
# Per-domain memory token types (MoT-inspired)
TOKEN_TYPE_MEMORY_A = 9
TOKEN_TYPE_MEMORY_B = 10
TOKEN_TYPE_MEMORY_C = 11
TOKEN_TYPE_MEMORY_D = 12
NUM_TOKEN_TYPES = 13

_SEQ_DOMAIN_TO_TYPE = {
    'seq_a': TOKEN_TYPE_SEQ_A,
    'seq_b': TOKEN_TYPE_SEQ_B,
    'seq_c': TOKEN_TYPE_SEQ_C,
    'seq_d': TOKEN_TYPE_SEQ_D,
}
_SEQ_DOMAIN_TO_MEMORY_TYPE = {
    'seq_a': TOKEN_TYPE_MEMORY_A,
    'seq_b': TOKEN_TYPE_MEMORY_B,
    'seq_c': TOKEN_TYPE_MEMORY_C,
    'seq_d': TOKEN_TYPE_MEMORY_D,
}
_SEQ_TYPE_TO_MEMORY_TYPE = {
    TOKEN_TYPE_SEQ_A: TOKEN_TYPE_MEMORY_A,
    TOKEN_TYPE_SEQ_B: TOKEN_TYPE_MEMORY_B,
    TOKEN_TYPE_SEQ_C: TOKEN_TYPE_MEMORY_C,
    TOKEN_TYPE_SEQ_D: TOKEN_TYPE_MEMORY_D,
}

# Topology-only IDs. DualQ tokens still share TOKEN_TYPE_DUAL_Q for type
# embeddings and FFN adapters, while these IDs preserve which sequence domain
# produced each six-token DualQ group for attention routing.
TOPOLOGY_DUAL_Q_A = 13
TOPOLOGY_DUAL_Q_B = 14
TOPOLOGY_DUAL_Q_C = 15
TOPOLOGY_DUAL_Q_D = 16
_SEQ_DOMAIN_TO_DUAL_Q_TOPOLOGY = {
    'seq_a': TOPOLOGY_DUAL_Q_A,
    'seq_b': TOPOLOGY_DUAL_Q_B,
    'seq_c': TOPOLOGY_DUAL_Q_C,
    'seq_d': TOPOLOGY_DUAL_Q_D,
}


class LowRankAdapter(nn.Module):
    """Low-rank adapter: x + B @ A(x)."""

    def __init__(self, d_model: int, rank: int = 16) -> None:
        super().__init__()
        self.down = nn.Linear(d_model, rank, bias=False)
        self.up = nn.Linear(rank, d_model, bias=False)
        nn.init.zeros_(self.up.weight)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.up(F.silu(self.down(x)))


class TypeConditionedFFN(nn.Module):
    """Shared SwiGLU + per-type low-rank adapter."""

    def __init__(
        self,
        d_model: int,
        hidden_mult: int = 4,
        num_types: int = NUM_TOKEN_TYPES,
        adapter_rank: int = 16,
        dropout: float = 0.0,
    ) -> None:
        super().__init__()
        self.shared = SwiGLU(d_model, hidden_mult)
        self.adapters = nn.ModuleList([
            LowRankAdapter(d_model, adapter_rank) for _ in range(num_types)
        ])
        self.norm = nn.LayerNorm(d_model)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: torch.Tensor, type_ids: torch.Tensor) -> torch.Tensor:
        h = self.norm(x)
        out = self.shared(h)
        for t_idx in range(len(self.adapters)):
            mask = (type_ids == t_idx)
            if mask.any():
                adapter_out = self.adapters[t_idx](h)
                out = out + adapter_out * mask.unsqueeze(-1).float()
        return x + self.dropout(out)


class UniRecBlock(nn.Module):
    """Unified ranking block: self-attention + type-conditioned FFN."""

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        hidden_mult: int = 4,
        dropout: float = 0.0,
        num_types: int = NUM_TOKEN_TYPES,
        adapter_rank: int = 16,
    ) -> None:
        super().__init__()
        self.norm_attn = nn.LayerNorm(d_model)
        self.attn = RoPEMultiheadAttention(
            d_model=d_model, num_heads=num_heads, dropout=dropout, rope_on_q=False,
        )
        self.ffn = TypeConditionedFFN(
            d_model, hidden_mult, num_types, adapter_rank, dropout,
        )

    def forward(
        self,
        x: torch.Tensor,
        type_ids: torch.Tensor,
        attn_mask: Optional[torch.Tensor] = None,
        key_padding_mask: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        h = self.norm_attn(x)
        attn_out, _ = self.attn(
            query=h, key=h, value=h,
            attn_mask=attn_mask,
            key_padding_mask=key_padding_mask,
        )
        x = x + attn_out
        x = self.ffn(x, type_ids)
        return x


class SemiLocalUniTokenBackbone(nn.Module):
    """UniToken backbone with a memory-augmented semi-local attention mask.

    Memory tokens attend to all tokens and all tokens can attend to memory.
    Sequence tokens attend to same-domain local windows plus memory. Non-seq
    tokens attend to memory, non-seq tokens, and recent sequence tokens.
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        num_layers: int = 4,
        hidden_mult: int = 4,
        dropout: float = 0.0,
        num_memory_tokens: int = 32,
        num_token_types: int = NUM_TOKEN_TYPES,
        adapter_rank: int = 16,
        local_window: int = 8,
        recent_window: int = 16,
    ) -> None:
        super().__init__()
        self.d_model = d_model
        self.num_memory_tokens = num_memory_tokens
        self.local_window = int(local_window)
        self.recent_window = int(recent_window)
        self.memory_tokens = nn.Parameter(torch.randn(num_memory_tokens, d_model) * 0.02)
        self.type_embedding = nn.Embedding(num_token_types, d_model)
        self.layers = nn.ModuleList([
            UniRecBlock(d_model, num_heads, hidden_mult, dropout, num_token_types, adapter_rank)
            for _ in range(num_layers)
        ])
        self.output_norm = nn.LayerNorm(d_model)

    def _build_semilocal_mask(self, type_ids: torch.Tensor) -> torch.Tensor:
        # type_ids: (N,), includes memory tokens.
        device = type_ids.device
        N = type_ids.shape[0]
        query_types = type_ids.unsqueeze(1)  # (N, 1)
        key_types = type_ids.unsqueeze(0)    # (1, N)
        memory_key = key_types == TOKEN_TYPE_MEMORY
        memory_query = query_types == TOKEN_TYPE_MEMORY
        seq_types = torch.tensor(
            [TOKEN_TYPE_SEQ_A, TOKEN_TYPE_SEQ_B, TOKEN_TYPE_SEQ_C, TOKEN_TYPE_SEQ_D],
            device=device,
        )
        query_is_seq = (query_types == seq_types.view(1, -1)).any(dim=1, keepdim=True)
        key_is_seq = (key_types == seq_types.view(-1, 1)).any(dim=0, keepdim=True)
        same_type = query_types == key_types
        pos = torch.arange(N, device=device)
        dist = (pos.unsqueeze(1) - pos.unsqueeze(0)).abs()
        local_same_domain = query_is_seq & key_is_seq & same_type & (dist <= self.local_window)

        # Recent keys: first recent_window tokens within each sequence domain.
        recent_key = torch.zeros(N, dtype=torch.bool, device=device)
        for seq_t in (TOKEN_TYPE_SEQ_A, TOKEN_TYPE_SEQ_B, TOKEN_TYPE_SEQ_C, TOKEN_TYPE_SEQ_D):
            idx = (type_ids == seq_t).nonzero(as_tuple=False).squeeze(-1)
            if idx.numel() > 0:
                recent_key[idx[: self.recent_window]] = True
        recent_key = recent_key.unsqueeze(0)

        non_seq_query = ~query_is_seq
        non_seq_key = ~key_is_seq
        non_seq_context = non_seq_query & (non_seq_key | recent_key)

        allow = memory_query | memory_key | local_same_domain | non_seq_context
        mask = torch.full((N, N), float('-inf'), device=device)
        mask = mask.masked_fill(allow, 0.0)
        return mask

    def forward(
        self,
        tokens: torch.Tensor,
        type_ids: torch.Tensor,
        token_mask: Optional[torch.Tensor] = None,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        B, N, D = tokens.shape
        device = tokens.device
        tokens = tokens + self.type_embedding(type_ids)
        mem = self.memory_tokens.unsqueeze(0).expand(B, -1, -1)
        mem_type = torch.full((B, self.num_memory_tokens), TOKEN_TYPE_MEMORY,
                              dtype=torch.long, device=device)
        tokens = torch.cat([mem, tokens], dim=1)
        type_ids = torch.cat([mem_type, type_ids], dim=1)
        if token_mask is not None:
            mem_mask = torch.zeros(B, self.num_memory_tokens, dtype=torch.bool, device=device)
            full_mask = torch.cat([mem_mask, token_mask], dim=1)
        else:
            full_mask = None
        attn_mask = self._build_semilocal_mask(type_ids[0])
        for layer in self.layers:
            tokens = layer(tokens, type_ids, attn_mask=attn_mask, key_padding_mask=full_mask)
        return self.output_norm(tokens), type_ids


class DomainMemorySemiLocalBackbone(nn.Module):
    """UniToken backbone with per-domain memory tokens and semi-local attention.

    MoT-inspired design: each sequence domain (seq_a/b/c/d) has its own memory
    slots, plus a set of global memory tokens.  The attention mask follows the
    semi-local pattern:

    - Global memory tokens attend to ALL tokens (full context).
    - Domain memory tokens attend to their own sequence/DualQ + all memory.
    - Sequence tokens attend to local window + their domain DualQ/memory + global memory.
    - Non-seq tokens attend to each other, all memory, and recent sequence tokens.

    This absorbs MoT's "separate processing per signal type" idea while keeping
    a single unified transformer (no separate transducer modules). The current
    implementation uses a dense SDPA mask to test the topology; unlike the
    paper's custom sparse kernels, it does not provide linear-time execution.
    """

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        num_layers: int = 4,
        hidden_mult: int = 4,
        dropout: float = 0.0,
        num_memory_tokens: int = 32,
        num_domain_memory_tokens: int = 8,
        num_token_types: int = NUM_TOKEN_TYPES,
        adapter_rank: int = 16,
        local_window: int = 8,
        recent_window: int = 16,
        seq_domains: Optional[List[str]] = None,
    ) -> None:
        super().__init__()
        self.d_model = d_model
        self.num_memory_tokens = num_memory_tokens
        self.num_domain_memory_tokens = num_domain_memory_tokens
        self.local_window = int(local_window)
        self.recent_window = int(recent_window)
        self.seq_domains = seq_domains or ['seq_a', 'seq_b', 'seq_c', 'seq_d']
        if self.local_window < 0 or self.recent_window < 0:
            raise ValueError("semi-local window sizes must be >= 0")

        # Global memory tokens
        self.memory_tokens = nn.Parameter(
            torch.randn(num_memory_tokens, d_model) * 0.02
        )
        # Per-domain memory tokens: {domain: Parameter(num_domain_memory, D)}
        self.domain_memory_tokens = nn.ParameterDict({
            domain: nn.Parameter(
                torch.randn(num_domain_memory_tokens, d_model) * 0.02
            )
            for domain in self.seq_domains
        })

        self.type_embedding = nn.Embedding(num_token_types, d_model)
        self.layers = nn.ModuleList([
            UniRecBlock(
                d_model, num_heads, hidden_mult, dropout,
                num_token_types, adapter_rank,
            )
            for _ in range(num_layers)
        ])
        self.output_norm = nn.LayerNorm(d_model)

    @property
    def total_memory_tokens(self) -> int:
        """Total number of prepended memory tokens (global + all domains)."""
        return self.num_memory_tokens + self.num_domain_memory_tokens * len(self.seq_domains)

    def _build_domain_memory_mask(
        self,
        topology_ids: torch.Tensor,
    ) -> torch.Tensor:
        """Build semi-local attention mask with per-domain memory tokens.

        Layout after prepending (type_ids order):
          [global_memory | domain_mem_a | domain_mem_b | domain_mem_c | domain_mem_d | original_tokens ...]

        Mask rules:
          1. Global memory queries attend to ALL keys.
          2. Domain memory queries attend to their own seq/DualQ + all memory keys.
          3. Sequence queries attend to:
             a. local window within same domain (diagonal band)
             b. their domain DualQ and memory keys
             c. global memory keys
          4. Non-seq queries (user/item/context/dual_q) attend to:
             a. all non-sequence and memory keys
             b. recent sequence keys (first recent_window per domain)
        """
        device = topology_ids.device
        N = topology_ids.shape[0]

        query_types = topology_ids.unsqueeze(1)  # (N, 1)
        key_types = topology_ids.unsqueeze(0)    # (1, N)

        # --- Memory masks ---
        global_mem_key = key_types == TOKEN_TYPE_MEMORY
        global_mem_query = query_types == TOKEN_TYPE_MEMORY

        # Domain memory: query and key masks per domain
        domain_mem_key_masks = {}
        domain_mem_query_masks = {}
        for domain in self.seq_domains:
            mem_t = _SEQ_DOMAIN_TO_MEMORY_TYPE[domain]
            domain_mem_key_masks[domain] = key_types == mem_t
            domain_mem_query_masks[domain] = query_types == mem_t

        all_memory_key = global_mem_key.clone()
        for domain in self.seq_domains:
            all_memory_key = all_memory_key | domain_mem_key_masks[domain]

        # --- Sequence masks ---
        seq_types = torch.tensor(
            [TOKEN_TYPE_SEQ_A, TOKEN_TYPE_SEQ_B, TOKEN_TYPE_SEQ_C, TOKEN_TYPE_SEQ_D],
            device=device,
        )
        query_is_seq = (query_types == seq_types.view(1, -1)).any(dim=1, keepdim=True)
        key_is_seq = (key_types == seq_types.view(-1, 1)).any(dim=0, keepdim=True)

        # Map each seq type to its domain memory type
        seq_to_domain_mem_key = {}
        for seq_t, mem_t in _SEQ_TYPE_TO_MEMORY_TYPE.items():
            seq_to_domain_mem_key[seq_t] = key_types == mem_t

        same_type = query_types == key_types

        # --- Rule 1: Global memory attends everything ---
        allow = global_mem_query.expand(N, N)

        # --- Rule 2: Domain memory attends its domain seq/Q + all memory ---
        for domain in self.seq_domains:
            seq_t = _SEQ_DOMAIN_TO_TYPE[domain]
            domain_seq_key = key_types == seq_t
            domain_q_key = key_types == _SEQ_DOMAIN_TO_DUAL_Q_TOPOLOGY[domain]
            domain_q = domain_mem_query_masks[domain]
            allow = allow | (
                domain_q & (domain_seq_key | domain_q_key | all_memory_key)
            )

        # --- Rule 3: Sequence tokens attend local window + domain memory + global memory ---
        pos = torch.arange(N, device=device)
        dist = (pos.unsqueeze(1) - pos.unsqueeze(0)).abs()
        local_same_domain = query_is_seq & key_is_seq & same_type & (dist <= self.local_window)

        # Each seq query attends to its own domain memory/Q + global memory.
        seq_domain_mem_key = torch.zeros(N, N, dtype=torch.bool, device=device)
        seq_domain_q_key = torch.zeros(N, N, dtype=torch.bool, device=device)
        for domain in self.seq_domains:
            seq_t = _SEQ_DOMAIN_TO_TYPE[domain]
            mem_key_mask = seq_to_domain_mem_key[seq_t]
            seq_q_mask = query_types == seq_t
            seq_domain_mem_key = seq_domain_mem_key | (seq_q_mask & mem_key_mask)
            domain_q_key = key_types == _SEQ_DOMAIN_TO_DUAL_Q_TOPOLOGY[domain]
            seq_domain_q_key = seq_domain_q_key | (seq_q_mask & domain_q_key)

        seq_attends_context = (
            seq_domain_mem_key
            | seq_domain_q_key
            | (query_is_seq & global_mem_key)
        )
        allow = allow | local_same_domain | seq_attends_context

        # --- Rule 4: Non-seq tokens attend all memory + recent seq ---
        non_seq_query = ~query_is_seq & ~global_mem_query
        for domain in self.seq_domains:
            non_seq_query = non_seq_query & ~domain_mem_query_masks[domain]

        # Recent keys: first recent_window tokens within each sequence domain
        recent_key = torch.zeros(N, dtype=torch.bool, device=device)
        for seq_t in (TOKEN_TYPE_SEQ_A, TOKEN_TYPE_SEQ_B, TOKEN_TYPE_SEQ_C, TOKEN_TYPE_SEQ_D):
            idx = (topology_ids == seq_t).nonzero(as_tuple=False).squeeze(-1)
            if idx.numel() > 0:
                recent_key[idx[:self.recent_window]] = True
        recent_key = recent_key.unsqueeze(0)  # (1, N)

        non_seq_key = ~key_is_seq & ~global_mem_key
        for domain in self.seq_domains:
            non_seq_key = non_seq_key & ~domain_mem_key_masks[domain]
        non_seq_context = non_seq_query & (
            non_seq_key | all_memory_key | recent_key
        )
        allow = allow | non_seq_context

        # Domain-aware DualQ queries see their complete own-domain sequence;
        # other domains remain restricted to the recent window above.
        for domain in self.seq_domains:
            domain_q_query = (
                query_types == _SEQ_DOMAIN_TO_DUAL_Q_TOPOLOGY[domain]
            )
            domain_seq_key = key_types == _SEQ_DOMAIN_TO_TYPE[domain]
            allow = allow | (domain_q_query & domain_seq_key)

        # Build final mask
        mask = torch.full((N, N), float('-inf'), device=device)
        mask = mask.masked_fill(allow, 0.0)
        return mask

    def forward(
        self,
        tokens: torch.Tensor,
        type_ids: torch.Tensor,
        token_mask: Optional[torch.Tensor] = None,
        topology_ids: Optional[torch.Tensor] = None,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        B, N, D = tokens.shape
        device = tokens.device
        if topology_ids is None:
            topology_ids = type_ids
        tokens = tokens + self.type_embedding(type_ids)

        # Prepend global memory tokens
        mem = self.memory_tokens.unsqueeze(0).expand(B, -1, -1)
        mem_type = torch.full(
            (B, self.num_memory_tokens), TOKEN_TYPE_MEMORY,
            dtype=torch.long, device=device,
        )

        # Prepend per-domain memory tokens
        domain_mem_list = []
        domain_mem_type_list = []
        for domain in self.seq_domains:
            dm = self.domain_memory_tokens[domain].unsqueeze(0).expand(B, -1, -1)
            domain_mem_list.append(dm)
            mem_t = _SEQ_DOMAIN_TO_MEMORY_TYPE[domain]
            domain_mem_type_list.append(
                torch.full((B, self.num_domain_memory_tokens), mem_t,
                            dtype=torch.long, device=device)
            )

        # Concat: [global_mem | domain_mem_a | domain_mem_b | ... | original_tokens]
        all_mem = [mem] + domain_mem_list
        all_mem_types = [mem_type] + domain_mem_type_list
        tokens = torch.cat(all_mem + [tokens], dim=1)
        type_ids = torch.cat(all_mem_types + [type_ids], dim=1)
        topology_ids = torch.cat(all_mem_types + [topology_ids], dim=1)

        if token_mask is not None:
            total_mem = self.total_memory_tokens
            mem_mask = torch.zeros(B, total_mem, dtype=torch.bool, device=device)
            full_mask = torch.cat([mem_mask, token_mask], dim=1)
        else:
            full_mask = None

        attn_mask = self._build_domain_memory_mask(topology_ids[0])

        for layer in self.layers:
            tokens = layer(tokens, type_ids, attn_mask=attn_mask, key_padding_mask=full_mask)

        return self.output_norm(tokens), type_ids


class TargetAwareReadout(nn.Module):
    """Item-conditioned readout from final token sequence."""

    def __init__(self, d_model: int, num_heads: int = 4) -> None:
        super().__init__()
        self.cross_attn = CrossAttention(d_model, num_heads, dropout=0.0, ln_mode='pre')
        self.proj = nn.Sequential(
            nn.Linear(3 * d_model, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
        )

    def forward(
        self,
        item_tokens: torch.Tensor,
        all_tokens: torch.Tensor,
        memory_tokens: torch.Tensor,
    ) -> torch.Tensor:
        readout = self.cross_attn(item_tokens, all_tokens)
        z = torch.cat([
            item_tokens.mean(dim=1),
            readout.mean(dim=1),
            memory_tokens.mean(dim=1),
        ], dim=-1)
        return self.proj(z)


class UniTokenBackbone(nn.Module):
    """Unified token backbone with memory tokens."""

    def __init__(
        self,
        d_model: int,
        num_heads: int,
        num_layers: int = 4,
        hidden_mult: int = 4,
        dropout: float = 0.0,
        num_memory_tokens: int = 32,
        num_token_types: int = NUM_TOKEN_TYPES,
        adapter_rank: int = 16,
    ) -> None:
        super().__init__()
        self.d_model = d_model
        self.num_memory_tokens = num_memory_tokens
        self.memory_tokens = nn.Parameter(torch.randn(num_memory_tokens, d_model) * 0.02)
        self.type_embedding = nn.Embedding(num_token_types, d_model)
        self.layers = nn.ModuleList([
            UniRecBlock(d_model, num_heads, hidden_mult, dropout, num_token_types, adapter_rank)
            for _ in range(num_layers)
        ])
        self.output_norm = nn.LayerNorm(d_model)

    def forward(
        self,
        tokens: torch.Tensor,
        type_ids: torch.Tensor,
        token_mask: Optional[torch.Tensor] = None,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        B, N, D = tokens.shape
        device = tokens.device
        tokens = tokens + self.type_embedding(type_ids)
        mem = self.memory_tokens.unsqueeze(0).expand(B, -1, -1)
        mem_type = torch.full((B, self.num_memory_tokens), TOKEN_TYPE_MEMORY,
                              dtype=torch.long, device=device)
        tokens = torch.cat([mem, tokens], dim=1)
        type_ids = torch.cat([mem_type, type_ids], dim=1)
        if token_mask is not None:
            mem_mask = torch.zeros(B, self.num_memory_tokens, dtype=torch.bool, device=device)
            full_mask = torch.cat([mem_mask, token_mask], dim=1)
        else:
            full_mask = None
        for layer in self.layers:
            tokens = layer(tokens, type_ids, key_padding_mask=full_mask)
        return self.output_norm(tokens), type_ids


class PCVRHyFormer(nn.Module):
    """PCVRHyFormer model for post-click conversion rate prediction.

    Combines MultiSeqHyFormerBlock and MultiSeqQueryGenerator to process
    multiple input sequences with non-sequence features.
    """

    def __init__(
        self,
        # Data schema
        user_int_feature_specs: List[Tuple[int, int, int]],
        item_int_feature_specs: List[Tuple[int, int, int]],
        user_dense_dim: int,
        item_dense_dim: int,
        seq_vocab_sizes: "dict[str, List[int]]",  # {domain: [vocab_size_per_fid, ...]}
        # NS grouping config (grouped by fid index)
        user_ns_groups: List[List[int]],
        item_ns_groups: List[List[int]],
        # Model hyperparameters
        d_model: int = 64,
        emb_dim: int = 64,
        num_queries: int = 1,
        num_hyformer_blocks: int = 2,
        num_heads: int = 4,
        seq_encoder_type: str = 'transformer',
        hidden_mult: int = 4,
        dropout_rate: float = 0.01,
        seq_top_k: int = 50,
        seq_causal: bool = False,
        action_num: int = 1,
        num_time_buckets: int = 65,
        rank_mixer_mode: str = 'full',
        rank_mixer_ffn_type: str = 'shared',
        use_rope: bool = False,
        rope_base: float = 10000.0,
        emb_skip_threshold: int = 0,
        seq_id_threshold: int = 10000,
        # NS tokenizer variant
        ns_tokenizer_type: str = 'rankmixer',
        user_ns_tokens: int = 0,
        item_ns_tokens: int = 0,
        use_req_time: bool = False,
        req_time_parts: str = 'hod,dow,weekend',
        use_ue_split: bool = False,
        ue_split_fids: Optional[Union[str, List[int]]] = '61,87',
        user_dense_feature_ids: Optional[List[int]] = None,
        user_dense_feature_dims: Optional[List[int]] = None,
        user_int_feature_ids: Optional[List[int]] = None,
        item_int_feature_ids: Optional[List[int]] = None,
        item_dense_feature_ids: Optional[List[int]] = None,
        item_dense_feature_dims: Optional[List[int]] = None,
        user_dense_token_groups: Union[str, List[List[int]]] = '',
        item_dense_token_groups: Union[str, List[List[int]]] = '',
        user_dense_log_fids: Optional[Union[str, List[int]]] = '',
        item_dense_log_fids: Optional[Union[str, List[int]]] = '',
        use_structured_dense_exact_v1: bool = False,
        query_pool_type: str = 'mean',
        recent_k: int = 5,
        query_generator_type: str = 'default',
        user_q_tokens: int = 4,
        item_q_tokens: int = 2,
        ui_pair_hidden_mult: int = 2,
        ui_summary_tokens: int = 0,
        ns_query_attn_heads: int = 4,
        ns_query_attn_layers: int = 1,
        ns_query_context: str = 'user,item,pair,summary',
        seq_target_pool_type: str = 'ui_summary',
        ui_summary_mode: str = 'free',
        num_interaction_layers: int = 0,
        interaction_expansion_factor: int = 4,
        interaction_gate_init: float = -3.0,
        interaction_dropout_rate: Optional[float] = None,
        use_seq_ns_din_fusion: bool = False,
        seq_ns_din_context: str = 'item',
        seq_ns_din_domains: str = 'all',
        seq_ns_din_hidden_mult: int = 2,
        seq_ns_din_chunk_size: int = 32,
        use_aligned_pair_tokenizer: bool = False,
        aligned_pair_fids: Optional[Union[str, List[int]]] = None,
        aligned_pair_tokens: int = 4,
        aligned_pair_materialization: str = "dataset",
        feature_semantics_version: int = FEATURE_SEMANTICS_LEGACY,
        legacy_fids: Optional[set] = None,
        # Round2best features
        use_seq_gap_buckets: bool = False,
        use_time_gap_domain_gates: bool = False,
        use_global_time_token: bool = False,
        num_global_time_features: int = 3,
        use_fid87_token_residual: bool = False,
        use_time_decay_summary: bool = False,
        item_oof_dense_dim: int = 0,
        # UniToken Memory-Mixer params
        num_memory_tokens: int = 32,
        num_domain_memory_tokens: int = 8,
        uni_adapter_rank: int = 16,
        uni_seq_pool_size: int = 32,
        uni_seq_pool_sizes: Union[str, Dict[str, int]] = '',
        uni_tail_summary_tokens: int = 0,
        semilocal_local_window: int = 8,
        semilocal_recent_window: int = 16,
    ) -> None:
        super().__init__()

        self.d_model = d_model
        self.emb_dim = emb_dim
        self.action_num = action_num
        self.num_queries = num_queries
        self.seq_domains = sorted(seq_vocab_sizes.keys())  # deterministic order
        self.num_sequences = len(self.seq_domains)
        self.num_time_buckets = num_time_buckets
        self.rank_mixer_mode = rank_mixer_mode
        self.rank_mixer_ffn_type = str(rank_mixer_ffn_type).lower()
        self.use_structured_dense_exact_v1 = bool(use_structured_dense_exact_v1)
        self._structured_dense_shapes_logged = False
        self.use_rope = use_rope
        self.emb_skip_threshold = emb_skip_threshold
        self.feature_semantics_version = _validate_feature_semantics_version(
            feature_semantics_version
        )
        logging.info(_feature_semantics_label(self.feature_semantics_version))
        self.seq_id_threshold = seq_id_threshold
        self.ns_tokenizer_type = ns_tokenizer_type
        self.query_generator_type = query_generator_type
        self.user_q_tokens = user_q_tokens
        self.item_q_tokens = item_q_tokens
        self.ui_summary_mode = ui_summary_mode
        self.num_interaction_layers = num_interaction_layers
        self.interaction_expansion_factor = interaction_expansion_factor
        self.interaction_gate_init = interaction_gate_init
        self.interaction_dropout_rate = (
            dropout_rate
            if interaction_dropout_rate is None or interaction_dropout_rate < 0
            else interaction_dropout_rate
        )
        self.use_seq_ns_din_fusion = bool(use_seq_ns_din_fusion)
        self.use_seq_gap_buckets = bool(use_seq_gap_buckets) and num_time_buckets > 0
        self.use_time_gap_domain_gates = bool(use_time_gap_domain_gates)
        self.use_global_time_token = bool(use_global_time_token)
        self.num_global_time_features = num_global_time_features
        self.use_fid87_token_residual = bool(use_fid87_token_residual)
        self.use_time_decay_summary = bool(use_time_decay_summary)
        self.has_item_oof_dense = int(item_oof_dense_dim) > 0
        self._item_oof_dense_dim = int(item_oof_dense_dim)
        self._num_memory_tokens = int(num_memory_tokens)
        self._num_domain_memory_tokens = int(num_domain_memory_tokens)
        self._uni_adapter_rank = int(uni_adapter_rank)
        self._uni_seq_pool_size = int(uni_seq_pool_size)
        self._uni_seq_pool_sizes: Dict[str, int] = {}
        if isinstance(uni_seq_pool_sizes, dict):
            pool_size_items = uni_seq_pool_sizes.items()
        else:
            pool_size_items = []
            for part in str(uni_seq_pool_sizes or '').split(','):
                part = part.strip()
                if not part:
                    continue
                if ':' not in part:
                    raise ValueError(
                        "uni_seq_pool_sizes must use domain:size entries"
                    )
                domain, size = part.split(':', 1)
                pool_size_items.append((domain.strip(), size.strip()))
        for domain, size in pool_size_items:
            domain = str(domain)
            size = int(size)
            if domain not in self.seq_domains:
                raise ValueError(f"Unknown domain in uni_seq_pool_sizes: {domain}")
            if size < 1:
                raise ValueError("uni sequence pool sizes must be >= 1")
            self._uni_seq_pool_sizes[domain] = size
        self._uni_tail_summary_tokens = int(uni_tail_summary_tokens)
        if self._uni_tail_summary_tokens < 0:
            raise ValueError("uni_tail_summary_tokens must be >= 0")
        self._semilocal_local_window = int(semilocal_local_window)
        self._semilocal_recent_window = int(semilocal_recent_window)

        # ================== NS Tokens Construction ==================

        if ns_tokenizer_type == 'group':
            # Original: one NS token per group
            self.user_ns_tokenizer = GroupNSTokenizer(
                feature_specs=user_int_feature_specs,
                groups=user_ns_groups,
                emb_dim=emb_dim,
                d_model=d_model,
                emb_skip_threshold=emb_skip_threshold,
                feature_semantics_version=self.feature_semantics_version,
            )
            num_user_ns = len(user_ns_groups)

            self.item_ns_tokenizer = GroupNSTokenizer(
                feature_specs=item_int_feature_specs,
                groups=item_ns_groups,
                emb_dim=emb_dim,
                d_model=d_model,
                emb_skip_threshold=emb_skip_threshold,
                feature_semantics_version=self.feature_semantics_version,
            )
            num_item_ns = len(item_ns_groups)
        elif ns_tokenizer_type == 'rankmixer':
            # RankMixer paper style: all embeddings cat → split → project
            # 0 means auto: fall back to group count
            if user_ns_tokens <= 0:
                user_ns_tokens = len(user_ns_groups)
            if item_ns_tokens <= 0:
                item_ns_tokens = len(item_ns_groups)
            self.user_ns_tokenizer = RankMixerNSTokenizer(
                feature_specs=user_int_feature_specs,
                groups=user_ns_groups,
                emb_dim=emb_dim,
                d_model=d_model,
                num_ns_tokens=user_ns_tokens,
                emb_skip_threshold=emb_skip_threshold,
                use_req_time=use_req_time,
                req_time_parts=req_time_parts,
                feature_semantics_version=self.feature_semantics_version,
                user_int_feature_ids=user_int_feature_ids,
                legacy_fids=legacy_fids,
            )
            num_user_ns = user_ns_tokens

            self.item_ns_tokenizer = RankMixerNSTokenizer(
                feature_specs=item_int_feature_specs,
                groups=item_ns_groups,
                emb_dim=emb_dim,
                d_model=d_model,
                num_ns_tokens=item_ns_tokens,
                emb_skip_threshold=emb_skip_threshold,
                feature_semantics_version=self.feature_semantics_version,
            )
            num_item_ns = item_ns_tokens
        else:
            raise ValueError(f"Unknown ns_tokenizer_type: {ns_tokenizer_type}")

        # User dense feature projection (if available)
        self.has_user_dense = user_dense_dim > 0
        parsed_user_dense_groups = _parse_dense_token_groups(user_dense_token_groups)
        if self.use_structured_dense_exact_v1:
            duplicated_fids = {87, 130, 131}.intersection(
                fid for group in parsed_user_dense_groups for fid in group
            )
            if duplicated_fids:
                raise ValueError(
                    "Structured user dense fids cannot also appear in ordinary "
                    f"dense groups: {sorted(duplicated_fids)}"
                )
        self.use_user_dense_tokens = bool(parsed_user_dense_groups)
        if self.use_user_dense_tokens and not self.has_user_dense:
            raise ValueError("user_dense_token_groups was set but user_dense is disabled")
        self.use_ue_split = (
            bool(use_ue_split) and self.has_user_dense and not self.use_user_dense_tokens
        )
        if self.use_structured_dense_exact_v1 and bool(use_ue_split):
            raise ValueError("ue_split cannot be combined with structured dense exact v1")
        self.num_user_dense_tokens = 0
        self.num_regular_user_dense_tokens = 0
        self.num_structured_user_dense_tokens = 0
        if self.use_user_dense_tokens:
            if user_dense_feature_ids is None or user_dense_feature_dims is None:
                raise ValueError("user_dense_token_groups requires user_dense feature metadata")
            self.user_dense_tokenizer = DenseGroupTokenizer(
                dense_feature_ids=user_dense_feature_ids,
                dense_feature_dims=user_dense_feature_dims,
                d_model=d_model,
                groups=user_dense_token_groups,
                output_mode='tokens',
                log_fids=user_dense_log_fids,
                log_prefix='UserDenseGroupTokenizer',
            )
            self.num_user_dense_tokens = self.user_dense_tokenizer.num_tokens
            self.num_regular_user_dense_tokens = self.user_dense_tokenizer.num_tokens
        elif self.use_ue_split:
            if user_dense_feature_ids is None or user_dense_feature_dims is None:
                raise ValueError("use_ue_split requires user_dense_feature_ids and user_dense_feature_dims")
            self.ue_split_tokenizer = DenseGroupTokenizer(
                dense_feature_ids=user_dense_feature_ids,
                dense_feature_dims=user_dense_feature_dims,
                d_model=d_model,
                groups=_make_ue_split_groups(user_dense_feature_ids, ue_split_fids),
                output_mode='weighted_sum',
                input_order='interleaved',
                log_prefix='UESplitDenseGroupTokenizer',
            )
            self.num_user_dense_tokens = 1
            self.num_regular_user_dense_tokens = 1
        elif self.has_user_dense and not self.use_structured_dense_exact_v1:
            self.user_dense_proj = nn.Sequential(
                nn.Linear(user_dense_dim, d_model),
                nn.LayerNorm(d_model),
            )
            self.num_user_dense_tokens = 1
            self.num_regular_user_dense_tokens = 1

        if self.use_structured_dense_exact_v1:
            if user_dense_feature_ids is None or user_dense_feature_dims is None:
                raise ValueError("Structured user dense requires feature metadata")
            self.structured_user_dense_encoder = StructuredUserDenseEncoder(
                dense_feature_ids=user_dense_feature_ids,
                dense_feature_dims=user_dense_feature_dims,
                d_model=d_model,
                use_fid87_token_residual=self.use_fid87_token_residual,
            )
            self.num_structured_user_dense_tokens = (
                self.structured_user_dense_encoder.num_tokens
            )
            self.num_user_dense_tokens += self.num_structured_user_dense_tokens

        self.use_aligned_pair_tokenizer = bool(use_aligned_pair_tokenizer)
        self.aligned_pair_materialization = str(aligned_pair_materialization).lower()
        if self.aligned_pair_materialization not in ("dataset", "model"):
            raise ValueError("aligned_pair_materialization must be 'dataset' or 'model'")
        self.num_aligned_pair_tokens = 0
        if self.use_aligned_pair_tokenizer:
            if user_int_feature_ids is None:
                raise ValueError("use_aligned_pair_tokenizer requires user_int_feature_ids")
            if user_dense_feature_ids is None or user_dense_feature_dims is None:
                raise ValueError(
                    "use_aligned_pair_tokenizer requires user_dense_feature_ids and "
                    "user_dense_feature_dims"
                )
            self.aligned_pair_tokenizer = AlignedIntDensePairTokenizer(
                pair_fids=aligned_pair_fids,
                user_int_feature_ids=user_int_feature_ids,
                user_int_feature_specs=user_int_feature_specs,
                user_dense_feature_ids=user_dense_feature_ids,
                user_dense_feature_dims=user_dense_feature_dims,
                emb_dim=emb_dim,
                d_model=d_model,
                num_pair_tokens=aligned_pair_tokens,
                feature_semantics_version=self.feature_semantics_version,
                log_fids=user_dense_log_fids,
                legacy_fids=legacy_fids,
            )
            self.num_aligned_pair_tokens = self.aligned_pair_tokenizer.num_pair_tokens
            self.num_user_dense_tokens += self.num_aligned_pair_tokens
            if self.aligned_pair_materialization == "model":
                int_by_fid = {
                    int(fid): (int(offset), int(length))
                    for fid, (_vocab_size, offset, length)
                    in zip(user_int_feature_ids, user_int_feature_specs)
                }
                dense_offsets = {}
                dense_offset = 0
                for fid, dim in zip(user_dense_feature_ids, user_dense_feature_dims):
                    dense_offsets[int(fid)] = (dense_offset, int(dim))
                    dense_offset += int(dim)
                int_indices = []
                dense_indices = []
                for fid in self.aligned_pair_tokenizer.pair_fids:
                    int_offset, int_len = int_by_fid[int(fid)]
                    dense_offset, dense_len = dense_offsets[int(fid)]
                    if int_len != dense_len:
                        raise ValueError(
                            f"aligned pair fid={fid} has mismatched int/dense dims: "
                            f"{int_len} vs {dense_len}"
                        )
                    int_indices.extend(range(int_offset, int_offset + int_len))
                    dense_indices.extend(range(dense_offset, dense_offset + dense_len))
                self.register_buffer(
                    "_aligned_pair_int_indices",
                    torch.tensor(int_indices, dtype=torch.long),
                    persistent=False,
                )
                self.register_buffer(
                    "_aligned_pair_dense_indices",
                    torch.tensor(dense_indices, dtype=torch.long),
                    persistent=False,
                )

        # Item dense feature projection (if available)
        self.has_item_dense = item_dense_dim > 0
        parsed_item_dense_groups = _parse_dense_token_groups(item_dense_token_groups)
        if self.use_structured_dense_exact_v1:
            duplicated_fids = {128}.intersection(
                fid for group in parsed_item_dense_groups for fid in group
            )
            if duplicated_fids:
                raise ValueError(
                    "Structured item dense fid 128 cannot also appear in ordinary "
                    "dense groups"
                )
        self.use_item_dense_tokens = bool(parsed_item_dense_groups)
        if self.use_item_dense_tokens and not self.has_item_dense:
            raise ValueError("item_dense_token_groups was set but item_dense is disabled")
        self.num_item_dense_tokens = 0
        self.num_regular_item_dense_tokens = 0
        self.num_structured_item_dense_tokens = 0
        if self.use_item_dense_tokens:
            if item_dense_feature_ids is None or item_dense_feature_dims is None:
                raise ValueError("item_dense_token_groups requires item_dense feature metadata")
            self.item_dense_tokenizer = DenseGroupTokenizer(
                dense_feature_ids=item_dense_feature_ids,
                dense_feature_dims=item_dense_feature_dims,
                d_model=d_model,
                groups=item_dense_token_groups,
                output_mode='tokens',
                log_fids=item_dense_log_fids,
                log_prefix='ItemDenseGroupTokenizer',
            )
            self.num_item_dense_tokens = self.item_dense_tokenizer.num_tokens
            self.num_regular_item_dense_tokens = self.item_dense_tokenizer.num_tokens
        elif self.has_item_dense and not self.use_structured_dense_exact_v1:
            self.item_dense_proj = nn.Sequential(
                nn.Linear(item_dense_dim, d_model),
                nn.LayerNorm(d_model),
            )
            self.num_item_dense_tokens = 1
            self.num_regular_item_dense_tokens = 1

        if self.use_structured_dense_exact_v1:
            if item_dense_feature_ids is None or item_dense_feature_dims is None:
                raise ValueError("Structured item dense requires feature metadata")
            self.structured_item_dense_encoder = StructuredItemDense128Encoder(
                dense_feature_ids=item_dense_feature_ids,
                dense_feature_dims=item_dense_feature_dims,
                d_model=d_model,
            )
            self.num_structured_item_dense_tokens = (
                self.structured_item_dense_encoder.num_tokens
            )
            self.num_item_dense_tokens += self.num_structured_item_dense_tokens

        # Total NS token count
        _global_time_extra = 1 if self.use_global_time_token else 0
        self.num_ns = (
            num_user_ns
            + self.num_user_dense_tokens
            + _global_time_extra
            + num_item_ns
            + self.num_item_dense_tokens
        )
        self.num_user_query_tokens = num_user_ns + self.num_user_dense_tokens + _global_time_extra
        self.num_item_query_tokens = num_item_ns + self.num_item_dense_tokens
        logging.info(
            "Dense token config: user_dense_tokens=%s, item_dense_tokens=%s, "
            "regular_user_dense=%s, structured_user_dense=%s, "
            "regular_item_dense=%s, structured_item_dense=%s, "
            "aligned_pair_tokens=%s",
            self.num_user_dense_tokens,
            self.num_item_dense_tokens,
            self.num_regular_user_dense_tokens,
            self.num_structured_user_dense_tokens,
            self.num_regular_item_dense_tokens,
            self.num_structured_item_dense_tokens,
            self.num_aligned_pair_tokens,
        )
        logging.info(
            "Query token split: user_query_tokens=%s, item_query_tokens=%s",
            self.num_user_query_tokens,
            self.num_item_query_tokens,
        )

        if num_interaction_layers > 0:
            self.deep_feature_interaction = DeepFeatureInteraction(
                d_model=d_model,
                expansion_factor=interaction_expansion_factor,
                num_layers=num_interaction_layers,
                dropout_rate=self.interaction_dropout_rate,
                gate_init=interaction_gate_init,
            )
        else:
            self.deep_feature_interaction = None
        logging.info(
            "DeepFeatureInteraction: num_layers=%s, expansion_factor=%s, "
            "gate_init=%s, dropout_rate=%s",
            num_interaction_layers,
            interaction_expansion_factor,
            interaction_gate_init,
            self.interaction_dropout_rate,
        )

        if self.use_seq_ns_din_fusion:
            self.seq_ns_din_fusion = SeqNSDINFusion(
                d_model=d_model,
                hidden_mult=seq_ns_din_hidden_mult,
                dropout=dropout_rate,
                context=seq_ns_din_context,
                domains=seq_ns_din_domains,
                chunk_size=seq_ns_din_chunk_size,
            )
            active_fusion_domains = [
                domain for domain in self.seq_domains
                if self.seq_ns_din_fusion._domain_enabled(domain)
            ]
            if not active_fusion_domains:
                raise ValueError(
                    "SeqNSDINFusion is enabled but seq_ns_din_domains matches no sequence domains"
                )
            logging.info(
                "SeqNSDINFusion: enabled=True, context=%s, domains=%s, "
                "active_domains=%s, hidden_mult=%s, chunk_size=%s",
                seq_ns_din_context,
                seq_ns_din_domains,
                active_fusion_domains,
                seq_ns_din_hidden_mult,
                seq_ns_din_chunk_size,
            )
        else:
            self.seq_ns_din_fusion = None
            logging.info("SeqNSDINFusion: enabled=False")

        # ================== Check d_model % T == 0 constraint (full mode only) ==================
        if query_generator_type in (
            'uni_token', 'dual_q_uni', 'semilocal_dual_q_uni', 'domain_mem_semilocal',
        ):
            pass  # Unified-token backbones do not use RankMixer's T constraint.
        elif query_generator_type == 'dual_q':
            # DualQ: RankMixer mixes only Q tokens (no NS)
            T = num_queries * self.num_sequences
            if rank_mixer_mode == 'full' and d_model % T != 0:
                valid_T_values = [t for t in range(1, d_model + 1) if d_model % t == 0]
                raise ValueError(
                    f"d_model={d_model} must be divisible by T={T}. "
                    f"Valid T values for d_model={d_model}: {valid_T_values}"
                )
        else:
            T = num_queries * self.num_sequences + self.num_ns
            if rank_mixer_mode == 'full' and d_model % T != 0:
                valid_T_values = [t for t in range(1, d_model + 1) if d_model % t == 0]
                raise ValueError(
                    f"d_model={d_model} must be divisible by T={T}. "
                    f"Valid T values for d_model={d_model}: {valid_T_values}"
                )

        # ================== Seq Tokens Embedding ==================
        # seq_id_threshold decides which sequence features receive extra id
        # dropout. emb_skip_threshold controls QRHashEmbed fallback.
        self.seq_id_emb_dropout = nn.Dropout(dropout_rate * 2)

        def _make_seq_embs(vocab_sizes):
            """Create sequence embedding list.

            High-cardinality features use QRHashEmbed when
            ``emb_skip_threshold`` is set; ``None`` is reserved for unused
            slots or features with no vocab info (vs<=0).
            """
            embs_raw = []
            for vs in vocab_sizes:
                embs_raw.append(_new_feature_embedding(
                    vs,
                    emb_dim,
                    emb_skip_threshold,
                    self.feature_semantics_version,
                ))
            module_list = nn.ModuleList([e for e in embs_raw if e is not None])
            # Map from position index to real index in module_list (-1 if unused/invalid).
            index_map = []
            real_idx = 0
            for e in embs_raw:
                if e is not None:
                    index_map.append(real_idx)
                    real_idx += 1
                else:
                    index_map.append(-1)
            is_id = [int(vs) > seq_id_threshold for vs in vocab_sizes]
            return module_list, index_map, is_id

        # ================== Dynamic Sequence Embeddings ==================
        self._seq_embs = nn.ModuleDict()
        self._seq_emb_index = {}    # domain -> index_map
        self._seq_is_id = {}        # domain -> is_id list
        self._seq_vocab_sizes = {}  # domain -> vocab_sizes list
        self._seq_proj = nn.ModuleDict()

        for domain in self.seq_domains:
            vs = seq_vocab_sizes[domain]
            embs, idx_map, is_id = _make_seq_embs(vs)
            self._seq_embs[domain] = embs
            self._seq_emb_index[domain] = idx_map
            self._seq_is_id[domain] = is_id
            self._seq_vocab_sizes[domain] = vs
            self._seq_proj[domain] = nn.Sequential(
                nn.Linear((len(vs) + 1) * emb_dim, d_model),  # +1 for ts_float
                nn.LayerNorm(d_model),
            )

        # ================== Time Interval Bucket Embedding (optional) ==================
        if num_time_buckets > 0:
            self.time_embedding = nn.Embedding(num_time_buckets, d_model, padding_idx=0)
        if self.use_seq_gap_buckets:
            self.gap_embedding = nn.Embedding(num_time_buckets, d_model, padding_idx=0)
        if self.use_time_gap_domain_gates:
            self.seq_time_gates = nn.ParameterDict({
                domain: nn.Parameter(torch.ones(1))
                for domain in self.seq_domains
            })
            self.seq_gap_gates = nn.ParameterDict({
                domain: nn.Parameter(torch.ones(1))
                for domain in self.seq_domains
            })

        # ================== Global Time Token (optional) ==================
        if self.use_global_time_token:
            global_time_vocab_sizes = [24, 7, 2]
            if num_global_time_features != len(global_time_vocab_sizes):
                raise ValueError(
                    f"num_global_time_features={num_global_time_features} does not match "
                    f"{len(global_time_vocab_sizes)}"
                )
            self.global_time_embs = nn.ModuleList([
                nn.Embedding(vs + 1, emb_dim, padding_idx=0)
                for vs in global_time_vocab_sizes
            ])
            self.global_time_proj = nn.Sequential(
                nn.Linear(num_global_time_features * emb_dim, d_model),
                nn.LayerNorm(d_model),
            )

        # ================== Per-position Time Float Projection ==================
        self._seq_ts_float_proj = nn.ModuleDict()
        for domain in self.seq_domains:
            self._seq_ts_float_proj[domain] = nn.Sequential(
                nn.Linear(TS_FLOAT_DIM, emb_dim),
                nn.LayerNorm(emb_dim),
            )

        # ================== Time Decay Summary (optional) ==================
        if self.use_time_decay_summary:
            self.tds_alpha = nn.Parameter(torch.full((self.num_sequences,), 0.5))
            self.tds_beta = nn.Parameter(torch.full((self.num_sequences,), 0.1))
            self.tds_summary_proj = nn.ModuleList(
                [nn.Linear(d_model, d_model) for _ in range(self.num_sequences)]
            )
            self.tds_gate = nn.ModuleList(
                [nn.Linear(2 * d_model, d_model) for _ in range(self.num_sequences)]
            )
            for proj, gate in zip(self.tds_summary_proj, self.tds_gate):
                nn.init.zeros_(proj.weight)
                nn.init.zeros_(proj.bias)
                nn.init.zeros_(gate.weight)
                nn.init.constant_(gate.bias, -3.0)

        # ================== Item OOF Dense Token (optional) ==================
        if self.has_item_oof_dense:
            self.item_oof_dense_proj = nn.Sequential(
                nn.Linear(self._item_oof_dense_dim, d_model),
                nn.LayerNorm(d_model),
                nn.SiLU(),
            )
            self.item_oof_gate = nn.Sequential(
                nn.Linear(3, 16),
                nn.SiLU(),
                nn.Linear(16, 1),
            )

        # ================== HyFormer Components ==================
        if query_generator_type == 'default':
            self.query_generator = MultiSeqQueryGenerator(
                d_model=d_model,
                num_ns=self.num_ns,
                num_queries=num_queries,
                num_sequences=self.num_sequences,
                hidden_mult=hidden_mult,
                query_pool_type=query_pool_type,
                recent_k=recent_k,
            )
        elif query_generator_type == 'ns_attn_ui_cross':
            if ui_summary_mode == 'typed':
                if num_queries != 4:
                    raise ValueError(
                        f"ui_summary_mode='typed' requires num_queries == 4, got {num_queries}"
                    )
                if self.num_user_dense_tokens <= 0:
                    raise ValueError(
                        "ui_summary_mode='typed' requires user dense tokens > 0"
                    )
                if self.num_item_dense_tokens <= 0:
                    raise ValueError(
                        "ui_summary_mode='typed' requires item dense tokens > 0"
                    )
                if num_user_ns <= 0:
                    raise ValueError(
                        "ui_summary_mode='typed' requires user int tokens > 0"
                    )
                if num_item_ns <= 0:
                    raise ValueError(
                        "ui_summary_mode='typed' requires item int tokens > 0"
                    )
            self.query_generator = NSAttentiveUICrossQueryGenerator(
                d_model=d_model,
                num_ns=self.num_ns,
                num_queries=num_queries,
                num_sequences=self.num_sequences,
                hidden_mult=hidden_mult,
                query_pool_type=query_pool_type,
                recent_k=recent_k,
                num_user_tokens=self.num_user_query_tokens,
                num_item_tokens=self.num_item_query_tokens,
                ui_pair_hidden_mult=ui_pair_hidden_mult,
                ui_summary_tokens=ui_summary_tokens,
                ns_query_attn_heads=ns_query_attn_heads,
                ns_query_attn_layers=ns_query_attn_layers,
                ns_query_context=ns_query_context,
                seq_target_pool_type=seq_target_pool_type,
                ui_summary_mode=ui_summary_mode,
                num_user_int_tokens=num_user_ns,
                num_user_dense_tokens=self.num_user_dense_tokens,
                num_item_int_tokens=num_item_ns,
                num_item_dense_tokens=self.num_item_dense_tokens,
                num_extra_user_tokens=1 if self.use_global_time_token else 0,
                dropout=dropout_rate,
            )
        elif query_generator_type == 'dual_q':
            expected_num_queries = user_q_tokens + item_q_tokens
            if num_queries != expected_num_queries:
                raise ValueError(
                    f"dual_q requires num_queries == user_q_tokens + item_q_tokens "
                    f"== {expected_num_queries}, got {num_queries}"
                )
            # hod_dim: extract from user_dense if available, else use 1 as placeholder
            hod_dim = 1
            if self.has_user_dense and hasattr(self, 'user_dense_feature_ids'):
                # Try to find hod dim from user dense; fallback to 1
                hod_dim = 1
            self.time_token_builder = TimeTokenBuilder(
                num_sequences=self.num_sequences,
                d_model=d_model,
                hod_dim=hod_dim,
                ts_stat_dim=TS_STAT_DIM,
            )
            self.query_generator = DualQWithPairContextGenerator(
                d_model=d_model,
                num_heads=num_heads,
                num_sequences=self.num_sequences,
                ts_stat_dim=TS_STAT_DIM,
                dropout=dropout_rate,
                user_q_tokens=user_q_tokens,
                item_q_tokens=item_q_tokens,
                num_user_int_tokens=num_user_ns,
                num_user_dense_tokens=self.num_user_dense_tokens,
                num_item_int_tokens=num_item_ns,
                num_item_dense_tokens=self.num_item_dense_tokens,
                ui_pair_hidden_mult=ui_pair_hidden_mult,
            )
        elif query_generator_type == 'uni_token':
            self.uni_backbone = UniTokenBackbone(
                d_model=d_model,
                num_heads=num_heads,
                num_layers=num_hyformer_blocks,
                hidden_mult=hidden_mult,
                dropout=dropout_rate,
                num_memory_tokens=getattr(self, '_num_memory_tokens', 32),
                adapter_rank=getattr(self, '_uni_adapter_rank', 16),
            )
            self.uni_readout = TargetAwareReadout(d_model=d_model, num_heads=num_heads)
        elif query_generator_type in ('dual_q_uni', 'semilocal_dual_q_uni'):
            # Combined: DualQ generates query tokens → fed into UniToken backbone
            hod_dim = 1
            self.time_token_builder = TimeTokenBuilder(
                num_sequences=self.num_sequences,
                d_model=d_model,
                hod_dim=hod_dim,
                ts_stat_dim=TS_STAT_DIM,
            )
            self.query_generator = DualQWithPairContextGenerator(
                d_model=d_model,
                num_heads=num_heads,
                num_sequences=self.num_sequences,
                ts_stat_dim=TS_STAT_DIM,
                dropout=dropout_rate,
                user_q_tokens=user_q_tokens,
                item_q_tokens=item_q_tokens,
                num_user_int_tokens=num_user_ns,
                num_user_dense_tokens=self.num_user_dense_tokens,
                num_item_int_tokens=num_item_ns,
                num_item_dense_tokens=self.num_item_dense_tokens,
                ui_pair_hidden_mult=ui_pair_hidden_mult,
            )
            backbone_cls = SemiLocalUniTokenBackbone if query_generator_type == 'semilocal_dual_q_uni' else UniTokenBackbone
            semilocal_kwargs = {}
            if query_generator_type == 'semilocal_dual_q_uni':
                semilocal_kwargs = {
                    'local_window': self._semilocal_local_window,
                    'recent_window': self._semilocal_recent_window,
                }
            self.uni_backbone = backbone_cls(
                d_model=d_model,
                num_heads=num_heads,
                num_layers=num_hyformer_blocks,
                hidden_mult=hidden_mult,
                dropout=dropout_rate,
                num_memory_tokens=getattr(self, '_num_memory_tokens', 32),
                adapter_rank=getattr(self, '_uni_adapter_rank', 16),
                **semilocal_kwargs,
            )
            self.uni_readout = TargetAwareReadout(d_model=d_model, num_heads=num_heads)
        elif query_generator_type == 'domain_mem_semilocal':
            # MoT-inspired: per-domain memory tokens + semi-local attention
            hod_dim = 1
            self.time_token_builder = TimeTokenBuilder(
                num_sequences=self.num_sequences,
                d_model=d_model,
                hod_dim=hod_dim,
                ts_stat_dim=TS_STAT_DIM,
            )
            self.query_generator = DualQWithPairContextGenerator(
                d_model=d_model,
                num_heads=num_heads,
                num_sequences=self.num_sequences,
                ts_stat_dim=TS_STAT_DIM,
                dropout=dropout_rate,
                user_q_tokens=user_q_tokens,
                item_q_tokens=item_q_tokens,
                num_user_int_tokens=num_user_ns,
                num_user_dense_tokens=self.num_user_dense_tokens,
                num_item_int_tokens=num_item_ns,
                num_item_dense_tokens=self.num_item_dense_tokens,
                ui_pair_hidden_mult=ui_pair_hidden_mult,
            )
            self.uni_backbone = DomainMemorySemiLocalBackbone(
                d_model=d_model,
                num_heads=num_heads,
                num_layers=num_hyformer_blocks,
                hidden_mult=hidden_mult,
                dropout=dropout_rate,
                num_memory_tokens=getattr(self, '_num_memory_tokens', 32),
                num_domain_memory_tokens=getattr(self, '_num_domain_memory_tokens', 8),
                adapter_rank=getattr(self, '_uni_adapter_rank', 16),
                local_window=self._semilocal_local_window,
                recent_window=self._semilocal_recent_window,
                seq_domains=self.seq_domains,
            )
        else:
            raise ValueError(
                "query_generator_type must be 'default', 'ns_attn_ui_cross', 'dual_q', 'uni_token', "
                "'dual_q_uni', 'semilocal_dual_q_uni', or 'domain_mem_semilocal', "
                f"got {query_generator_type!r}"
            )

        # MultiSeqHyFormerBlock stack (dual_q uses Q-only blocks, uni_token uses its own)
        if query_generator_type in ('uni_token', 'dual_q_uni', 'semilocal_dual_q_uni', 'domain_mem_semilocal'):
            self.blocks = nn.ModuleList()  # UniTokenBackbone has its own layers
        elif query_generator_type == 'dual_q':
            self.blocks = nn.ModuleList([
                DualQMultiSeqHyFormerBlock(
                    d_model=d_model,
                    num_heads=num_heads,
                    num_queries=num_queries,
                    num_sequences=self.num_sequences,
                    seq_encoder_type=seq_encoder_type,
                    hidden_mult=hidden_mult,
                    dropout=dropout_rate,
                    top_k=seq_top_k,
                    causal=seq_causal,
                    rank_mixer_mode=rank_mixer_mode,
                )
                for _ in range(num_hyformer_blocks)
            ])
        else:
            self.blocks = nn.ModuleList([
                MultiSeqHyFormerBlock(
                    d_model=d_model,
                    num_heads=num_heads,
                    num_queries=num_queries,
                    num_ns=self.num_ns,
                    num_sequences=self.num_sequences,
                    seq_encoder_type=seq_encoder_type,
                    hidden_mult=hidden_mult,
                    dropout=dropout_rate,
                    top_k=seq_top_k,
                    causal=seq_causal,
                    rank_mixer_mode=rank_mixer_mode,
                    rank_mixer_ffn_type=self.rank_mixer_ffn_type,
            )
            for _ in range(num_hyformer_blocks)
        ])

        # ================== RoPE ==================
        if use_rope:
            head_dim = d_model // num_heads
            self.rotary_emb = RotaryEmbedding(dim=head_dim, base=rope_base)
        else:
            self.rotary_emb = None

        # Output projection
        self.output_proj = nn.Sequential(
            nn.Linear(num_queries * self.num_sequences * d_model, d_model),
            nn.LayerNorm(d_model),
        )

        # Dropout
        self.emb_dropout = nn.Dropout(dropout_rate)

        # Classifier
        classifier_input_dim = (
            (3 + self.num_sequences) * d_model
            if query_generator_type == 'domain_mem_semilocal'
            else d_model
        )
        self.clsfier = nn.Sequential(
            nn.Linear(classifier_input_dim, d_model),
            nn.LayerNorm(d_model),
            nn.SiLU(),
            nn.Dropout(dropout_rate),
            nn.Linear(d_model, action_num)
        )

        # Initialize parameters
        self._init_params()

        # Log sparse embedding construction stats. emb_skip_threshold switches
        # high-cardinality features to QRHashEmbed; it does not drop them.
        if emb_skip_threshold > 0:
            def _count_qr_and_unused(vocab_sizes, emb_index, modules):
                qr = 0
                unused = 0
                for idx in emb_index:
                    if idx == -1:
                        unused += 1
                    elif isinstance(modules[idx], QRHashEmbed):
                        qr += 1
                return qr, unused, len(vocab_sizes)
            for domain in self.seq_domains:
                qr, unused, t = _count_qr_and_unused(
                    self._seq_vocab_sizes[domain],
                    self._seq_emb_index[domain],
                    self._seq_embs[domain],
                )
                logging.info(
                    "%s QRHashEmbed features: %s/%s; unused or invalid-vocab features: %s/%s",
                    domain, qr, t, unused, t,
                )
            for name, tokenizer in [
                ("user_ns", self.user_ns_tokenizer),
                ("item_ns", self.item_ns_tokenizer),
            ]:
                qr, unused, t = _count_qr_and_unused(
                    [spec[0] for spec in tokenizer.feature_specs],
                    tokenizer._emb_index,
                    tokenizer.embs,
                )
                logging.info(
                    "%s QRHashEmbed features: %s/%s; unused or invalid-vocab features: %s/%s",
                    name, qr, t, unused, t,
                )

    def _init_params(self) -> None:
        """Applies Xavier initialization to all embedding weights."""
        for domain in self.seq_domains:
            for emb in self._seq_embs[domain]:
                _xavier_init_sparse_embedding_module(emb)

        for tokenizer in [self.user_ns_tokenizer, self.item_ns_tokenizer]:
            for emb in tokenizer.embs:
                _xavier_init_sparse_embedding_module(emb)

        if self.use_aligned_pair_tokenizer:
            for emb in self.aligned_pair_tokenizer.embs:
                _xavier_init_sparse_embedding_module(emb)

        if self.num_time_buckets > 0:
            nn.init.xavier_normal_(self.time_embedding.weight.data)
            self.time_embedding.weight.data[0, :] = 0
        if self.use_seq_gap_buckets:
            nn.init.xavier_normal_(self.gap_embedding.weight.data)
            self.gap_embedding.weight.data[0, :] = 0
        if self.use_global_time_token:
            for emb in self.global_time_embs:
                nn.init.xavier_normal_(emb.weight.data)
                emb.weight.data[0, :] = 0

        for attr in ('req_hod_emb', 'req_dow_emb', 'req_weekend_emb'):
            if hasattr(self.user_ns_tokenizer, attr):
                emb = getattr(self.user_ns_tokenizer, attr)
                nn.init.xavier_normal_(emb.weight.data)
                emb.weight.data[0, :] = 0

    @staticmethod
    def _parse_sparse_reinit_components(components: str) -> "set[str]":
        valid = {"seq", "user", "item", "pair"}
        text = (components or "all").strip().lower()
        if not text or text == "all":
            return set(valid)
        out = {part.strip() for part in text.split(",") if part.strip()}
        unknown = out - valid
        if unknown:
            raise ValueError(
                f"Invalid sparse_reinit_components values: {sorted(unknown)}; "
                f"valid values are all,{','.join(sorted(valid))}"
            )
        return out

    def reinit_high_cardinality_params(
        self,
        cardinality_threshold: int,
        reinit_mode: str = "xavier",
        noise_std: float = 1e-5,
        keep_ratio: float = 0.0,
        components: str = "all",
    ) -> Tuple["set[int]", Dict[str, Any]]:
        """Reinitializes eligible sparse embeddings.

        Preserves time/request-time embeddings and all non-sparse parameters.

        Args:
            cardinality_threshold: Only embeddings with vocab_size exceeding
                this value are reinitialized.
            reinit_mode: One of xavier, center_noise, center_blend, none.
            noise_std: Gaussian noise std for center modes.
            keep_ratio: Old-weight retention for center_blend.
            components: all or comma-separated seq,user,item,pair.

        Returns:
            A set of data_ptr() values for reinitialized parameters, plus stats.
        """
        if int(cardinality_threshold) < 0:
            raise ValueError("cardinality_threshold must be >= 0")
        selected = self._parse_sparse_reinit_components(components)
        mode = str(reinit_mode).strip().lower()

        reinit_ptrs = set()
        stats: Dict[str, Any] = {
            "reinit_mode": mode,
            "noise_std": float(noise_std),
            "keep_ratio": float(keep_ratio),
            "cardinality_threshold": int(cardinality_threshold),
            "components": ",".join(sorted(selected)),
            "embedding_modules": 0,
            "qr_modules": 0,
            "reinitialized_modules": 0,
            "reinitialized_param_tensors": 0,
            "skipped_modules": 0,
        }

        def _maybe_reinit(module: nn.Module, vocab_size: int) -> None:
            if isinstance(module, QRHashEmbed):
                stats["qr_modules"] += 1
            elif isinstance(module, nn.Embedding):
                stats["embedding_modules"] += 1
            if int(vocab_size) > int(cardinality_threshold):
                ptrs = _reinit_sparse_embedding_module(
                    module, mode=mode, noise_std=noise_std, keep_ratio=keep_ratio
                )
                if ptrs:
                    reinit_ptrs.update(ptrs)
                    stats["reinitialized_modules"] += 1
                    stats["reinitialized_param_tensors"] += len(ptrs)
                else:
                    stats["skipped_modules"] += 1
            else:
                stats["skipped_modules"] += 1

        if "seq" in selected:
            for emb_list, vocab_sizes, emb_index in [
                (self._seq_embs[d], self._seq_vocab_sizes[d], self._seq_emb_index[d])
                for d in self.seq_domains
            ]:
                for i, vs in enumerate(vocab_sizes):
                    real_idx = emb_index[i]
                    if real_idx == -1:
                        continue
                    _maybe_reinit(emb_list[real_idx], int(vs))

        for tokenizer, specs, component_name in [
            (self.user_ns_tokenizer, self.user_ns_tokenizer.feature_specs, "user"),
            (self.item_ns_tokenizer, self.item_ns_tokenizer.feature_specs, "item"),
        ]:
            if component_name not in selected:
                continue
            for i, (vs, offset, length) in enumerate(specs):
                real_idx = tokenizer._emb_index[i]
                if real_idx == -1:
                    continue
                _maybe_reinit(tokenizer.embs[real_idx], int(vs))

        if self.use_aligned_pair_tokenizer and "pair" in selected:
            tokenizer = self.aligned_pair_tokenizer
            for i, (_fid, vs, _offset, _length) in enumerate(tokenizer.pair_specs):
                real_idx = tokenizer._emb_index[i]
                if real_idx == -1:
                    continue
                _maybe_reinit(tokenizer.embs[real_idx], int(vs))

        logging.info(
            "Sparse reinit model stats: mode=%s components=%s threshold=%s "
            "embedding_modules=%s qr_modules=%s reinitialized_modules=%s "
            "reinitialized_param_tensors=%s skipped_modules=%s",
            mode,
            components,
            cardinality_threshold,
            stats["embedding_modules"],
            stats["qr_modules"],
            stats["reinitialized_modules"],
            stats["reinitialized_param_tensors"],
            stats["skipped_modules"],
        )
        return reinit_ptrs, stats

    def get_sparse_params(self) -> List[nn.Parameter]:
        """Returns all embedding table parameters (optimized with Adagrad)."""
        sparse_params = set()
        for module in self.modules():
            if isinstance(module, nn.Embedding):
                sparse_params.add(module.weight.data_ptr())
        return [p for p in self.parameters() if p.data_ptr() in sparse_params]

    def get_dense_params(self) -> List[nn.Parameter]:
        """Returns all non-embedding parameters (optimized with AdamW)."""
        sparse_ptrs = {p.data_ptr() for p in self.get_sparse_params()}
        return [p for p in self.parameters() if p.data_ptr() not in sparse_ptrs]

    def _apply_deep_feature_interaction(
        self,
        ns_tokens: torch.Tensor,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
    ) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        if self.deep_feature_interaction is None:
            return ns_tokens, user_tokens, item_tokens
        ns_tokens = self.deep_feature_interaction(ns_tokens)
        user_tokens = ns_tokens[:, :self.num_user_query_tokens, :]
        item_tokens = ns_tokens[:, self.num_user_query_tokens:, :]
        return ns_tokens, user_tokens, item_tokens

    def _apply_seq_ns_din_fusion(
        self,
        seq_tokens_list: List[torch.Tensor],
        seq_masks_list: List[torch.Tensor],
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
        ns_tokens: torch.Tensor,
    ) -> List[torch.Tensor]:
        if self.seq_ns_din_fusion is None:
            return seq_tokens_list
        return self.seq_ns_din_fusion(
            seq_tokens_list=seq_tokens_list,
            seq_padding_masks=seq_masks_list,
            seq_domains=self.seq_domains,
            user_tokens=user_tokens,
            item_tokens=item_tokens,
            ns_tokens=ns_tokens,
        )

    def _embed_seq_domain(
        self,
        domain: str,
        seq: torch.Tensor,
        sideinfo_embs: nn.ModuleList,
        proj: nn.Module,
        is_id: List[bool],
        emb_index: List[int],
        time_bucket_ids: torch.Tensor,
        gap_bucket_ids: Optional[torch.Tensor] = None,
        ts_float_feats: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """Embeds a sequence domain by concatenating sideinfo embeddings and projecting to d_model."""
        B, S, L = seq.shape
        emb_list = []
        for i in range(S):
            real_idx = emb_index[i] if i < len(emb_index) else -1
            if real_idx == -1:
                emb_list.append(seq.new_zeros(B, L, self.emb_dim, dtype=torch.float))
            else:
                emb = sideinfo_embs[real_idx]
                e = emb(seq[:, i, :])  # (B, L, emb_dim)
                if is_id[i] and self.training:
                    e = self.seq_id_emb_dropout(e)
                emb_list.append(e)

        # Per-position time float features (ts_float_feats: B, F, L)
        if ts_float_feats is not None and domain in self._seq_ts_float_proj:
            ts_emb = self._seq_ts_float_proj[domain](
                ts_float_feats.transpose(1, 2).contiguous()
            )  # (B, L, emb_dim)
            emb_list.append(ts_emb)

        cat_emb = torch.cat(emb_list, dim=-1)  # (B, L, (S+1)*emb_dim)
        token_emb = F.gelu(proj(cat_emb))  # (B, L, D)

        # Add time bucket embedding (all-zero ids produce zero vectors via padding_idx=0)
        if self.num_time_buckets > 0:
            tb_emb = self.time_embedding(time_bucket_ids)
            if self.use_time_gap_domain_gates and domain in self.seq_time_gates:
                tb_emb = tb_emb * self.seq_time_gates[domain].view(1, 1, 1)
            token_emb = token_emb + tb_emb

        # Add gap bucket embedding
        if self.use_seq_gap_buckets and gap_bucket_ids is not None:
            gb_emb = self.gap_embedding(gap_bucket_ids)
            if self.use_time_gap_domain_gates and domain in self.seq_gap_gates:
                gb_emb = gb_emb * self.seq_gap_gates[domain].view(1, 1, 1)
            token_emb = token_emb + gb_emb

        return token_emb

    def _make_padding_mask(
        self, seq_len: torch.Tensor, max_len: int
    ) -> torch.Tensor:
        """Generates a padding mask from sequence lengths."""
        device = seq_len.device
        idx = torch.arange(max_len, device=device).unsqueeze(0)  # (1, max_len)
        return idx >= seq_len.unsqueeze(1)  # (B, max_len)

    def _run_multi_seq_blocks(
        self,
        q_tokens_list: list,
        ns_tokens: torch.Tensor,
        seq_tokens_list: list,
        seq_masks_list: list,
        apply_dropout: bool = True,
        inputs: Optional[ModelInput] = None,
    ) -> torch.Tensor:
        """Runs the multi-sequence block stack with dropout and output projection."""
        if apply_dropout:
            q_tokens_list = [self.emb_dropout(q) for q in q_tokens_list]
            ns_tokens = self.emb_dropout(ns_tokens)
            seq_tokens_list = [self.emb_dropout(s) for s in seq_tokens_list]

        # Snapshot pre-block seq tokens for time decay summary
        pre_block_seqs = list(seq_tokens_list)
        pre_block_masks = list(seq_masks_list)

        curr_qs = q_tokens_list
        curr_ns = ns_tokens
        curr_seqs = seq_tokens_list
        curr_masks = seq_masks_list

        for block in self.blocks:
            # Precompute RoPE cos/sin for each sequence
            rope_cos_list = None
            rope_sin_list = None
            if self.rotary_emb is not None:
                rope_cos_list = []
                rope_sin_list = []
                device = curr_seqs[0].device
                for seq_i in curr_seqs:
                    seq_len = seq_i.shape[1]
                    cos, sin = self.rotary_emb(seq_len, device)
                    rope_cos_list.append(cos)
                    rope_sin_list.append(sin)

            curr_qs, curr_ns, curr_seqs, curr_masks = block(
                q_tokens_list=curr_qs,
                ns_tokens=curr_ns,
                seq_tokens_list=curr_seqs,
                seq_padding_masks=curr_masks,
                rope_cos_list=rope_cos_list,
                rope_sin_list=rope_sin_list,
            )

        # Time decay summary (optional)
        if self.use_time_decay_summary and inputs is not None:
            float_lookup = inputs.seq_ts_float_feats if inputs.seq_ts_float_feats else None
            if float_lookup is not None:
                curr_qs = self._apply_time_decay_summary(
                    curr_qs, pre_block_seqs, pre_block_masks, float_lookup,
                )

        # Output: concatenate all sequences' Q tokens then project via MLP
        B = curr_qs[0].shape[0]
        all_q = torch.cat(curr_qs, dim=1)  # (B, Nq*S, D)
        output = all_q.view(B, -1)  # (B, Nq*S*D)
        output = self.output_proj(output)  # (B, D)

        return output

    def _aligned_pair_inputs(
        self,
        inputs: ModelInput,
    ) -> Tuple[torch.Tensor, torch.Tensor, Optional[torch.Tensor]]:
        """Resolve aligned-pair tensors from Dataset output or model-side slices."""
        if not self.use_aligned_pair_tokenizer:
            raise RuntimeError("_aligned_pair_inputs called while tokenizer is disabled")
        if self.aligned_pair_materialization == "model":
            int_feats = inputs.user_int_feats.index_select(
                1, self._aligned_pair_int_indices.to(inputs.user_int_feats.device)
            )
            dense_feats = inputs.user_dense_feats.index_select(
                1, self._aligned_pair_dense_indices.to(inputs.user_dense_feats.device)
            )
            dense_missing = None
            if self.feature_semantics_version == FEATURE_SEMANTICS_DISTINCT:
                if inputs.user_dense_missing_mask is None:
                    raise ValueError(
                        "aligned_pair_materialization='model' with "
                        "feature_semantics_version=2 requires user_dense_missing_mask"
                    )
                dense_missing = inputs.user_dense_missing_mask.index_select(
                    1,
                    self._aligned_pair_dense_indices.to(inputs.user_dense_missing_mask.device),
                )
            return int_feats, dense_feats, dense_missing

        if inputs.aligned_pair_int_feats is None or inputs.aligned_pair_dense_feats is None:
            raise ValueError(
                "use_aligned_pair_tokenizer=True but ModelInput is missing "
                "aligned_pair_int_feats/aligned_pair_dense_feats"
            )
        if (
            self.feature_semantics_version == FEATURE_SEMANTICS_DISTINCT
            and inputs.aligned_pair_dense_missing_mask is None
        ):
            raise ValueError(
                "feature_semantics_version=2 requires "
                "aligned_pair_dense_missing_mask for aligned pair tokenizer"
            )
        return (
            inputs.aligned_pair_int_feats,
            inputs.aligned_pair_dense_feats,
            inputs.aligned_pair_dense_missing_mask,
        )

    def _get_ts_stat_feats(self, inputs: ModelInput) -> List[torch.Tensor]:
        """Gather per-domain ts_stat_feats, zero-filling when absent."""
        B = inputs.user_int_feats.shape[0]
        if inputs.seq_ts_stat_feats is not None:
            return [inputs.seq_ts_stat_feats[d] for d in self.seq_domains]
        # Zero-fill: no time stats available
        device = inputs.user_int_feats.device
        return [torch.zeros(B, TS_STAT_DIM, dtype=torch.float32, device=device)
                for _ in self.seq_domains]

    def _get_seq_lens_list(self, inputs: ModelInput) -> List[torch.Tensor]:
        """Gather per-domain sequence lengths."""
        return [inputs.seq_lens[d] for d in self.seq_domains]

    def _build_hod_feats(self, inputs: ModelInput) -> torch.Tensor:
        """Extract hour-of-day features for TimeTokenBuilder."""
        B = inputs.user_int_feats.shape[0]
        device = inputs.user_int_feats.device
        if inputs.req_hod is not None:
            return inputs.req_hod.float().unsqueeze(-1)  # (B, 1)
        # Fallback: zero
        return torch.zeros(B, 1, dtype=torch.float32, device=device)

    def _build_global_time_token(self, inputs: ModelInput) -> torch.Tensor:
        """Build global time token from req_hod/dow/weekend embeddings."""
        B = inputs.user_int_feats.shape[0]
        device = inputs.user_int_feats.device
        time_feats = inputs.global_time_feats
        if time_feats is None:
            # Fallback: build from req_hod/dow/weekend if available
            parts = []
            if inputs.req_hod is not None:
                parts.append(inputs.req_hod.long().clamp(0, 23))
            else:
                parts.append(torch.zeros(B, dtype=torch.long, device=device))
            if inputs.req_dow is not None:
                parts.append(inputs.req_dow.long().clamp(0, 6))
            else:
                parts.append(torch.zeros(B, dtype=torch.long, device=device))
            if inputs.req_weekend is not None:
                parts.append(inputs.req_weekend.long().clamp(0, 1))
            else:
                parts.append(torch.zeros(B, dtype=torch.long, device=device))
            time_feats = torch.stack(parts, dim=1)  # (B, 3)

        per_feat: List[torch.Tensor] = []
        for fi, emb in enumerate(self.global_time_embs):
            ids = time_feats[:, fi].long().clamp(0, emb.num_embeddings - 1)
            per_feat.append(emb(ids))
        cat = torch.cat(per_feat, dim=-1)
        return F.silu(self.global_time_proj(cat)).unsqueeze(1)  # (B, 1, D)

    def _apply_time_decay_summary(
        self,
        running_qs: List[torch.Tensor],
        pre_block_seqs: List[torch.Tensor],
        pre_block_masks: List[torch.Tensor],
        seq_ts_float_feats: Dict[str, torch.Tensor],
    ) -> List[torch.Tensor]:
        """Per-domain recency-weighted summary fused into the item-side query.

        Weight = softmax(-alpha * log1p(diff_days) - beta * inter_gap).
        Summary is sigmoid-gated and added to the last query of each domain.
        """
        out: List[torch.Tensor] = []
        for i, domain in enumerate(self.seq_domains):
            ts_feats = seq_ts_float_feats.get(domain)
            if ts_feats is None:
                out.append(running_qs[i])
                continue
            delta = ts_feats[:, 0, :]               # log1p(diff_days)
            gap = ts_feats[:, 7, :]                 # inter-event gap
            alpha = F.softplus(self.tds_alpha[i])
            beta = F.softplus(self.tds_beta[i])
            logits = -alpha * delta - beta * gap    # (B, L)
            logits = logits.masked_fill(pre_block_masks[i], float("-inf"))
            all_pad = pre_block_masks[i].all(dim=-1, keepdim=True)
            logits = torch.where(all_pad, torch.zeros_like(logits), logits)
            w = F.softmax(logits, dim=-1).unsqueeze(-1)   # (B, L, 1)
            summary = (pre_block_seqs[i] * w).sum(dim=1)  # (B, D)
            summary = self.tds_summary_proj[i](summary)
            item_q = running_qs[i][:, -1, :]              # (B, D)
            gate = torch.sigmoid(
                self.tds_gate[i](torch.cat([item_q, summary], dim=-1))
            )
            new_q = running_qs[i].clone()
            new_q[:, -1, :] = item_q + gate * summary
            out.append(new_q)
        return out

    def _generate_dual_q_tokens(
        self,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
        inputs: ModelInput,
        seq_masks_list: List[torch.Tensor],
    ) -> List[torch.Tensor]:
        """Generate Q tokens using DualQGenerator with time context."""
        ts_stats = self._get_ts_stat_feats(inputs)
        seq_lens_list = self._get_seq_lens_list(inputs)
        hod_feats = self._build_hod_feats(inputs)

        time_token = self.time_token_builder(hod_feats, ts_stats, seq_lens_list)
        q_tokens_list = self.query_generator(
            user_tokens, item_tokens, time_token, ts_stats
        )
        return q_tokens_list

    def _run_dual_q_blocks(
        self,
        q_tokens_list: list,
        seq_tokens_list: list,
        seq_masks_list: list,
        apply_dropout: bool = True,
        inputs: Optional[ModelInput] = None,
    ) -> torch.Tensor:
        """Run DualQMultiSeqHyFormerBlock stack (Q-only mixing, no NS)."""
        if apply_dropout:
            q_tokens_list = [self.emb_dropout(q) for q in q_tokens_list]
            seq_tokens_list = [self.emb_dropout(s) for s in seq_tokens_list]

        pre_block_seqs = list(seq_tokens_list)
        pre_block_masks = list(seq_masks_list)

        curr_qs = q_tokens_list
        curr_seqs = seq_tokens_list
        curr_masks = seq_masks_list

        for block in self.blocks:
            rope_cos_list = None
            rope_sin_list = None
            if self.rotary_emb is not None:
                rope_cos_list = []
                rope_sin_list = []
                device = curr_seqs[0].device
                for seq_i in curr_seqs:
                    cos, sin = self.rotary_emb(seq_i.shape[1], device)
                    rope_cos_list.append(cos)
                    rope_sin_list.append(sin)

            curr_qs, curr_seqs, curr_masks = block(
                q_tokens_list=curr_qs,
                seq_tokens_list=curr_seqs,
                seq_padding_masks=curr_masks,
                rope_cos_list=rope_cos_list,
                rope_sin_list=rope_sin_list,
            )

        # Time decay summary (optional)
        if self.use_time_decay_summary and inputs is not None:
            float_lookup = inputs.seq_ts_float_feats if inputs.seq_ts_float_feats else None
            if float_lookup is not None:
                curr_qs = self._apply_time_decay_summary(
                    curr_qs, pre_block_seqs, pre_block_masks, float_lookup,
                )

        B = curr_qs[0].shape[0]
        flat = torch.cat(curr_qs, dim=1).view(B, -1)
        return self.output_proj(flat)

    def forward(self, inputs: ModelInput) -> torch.Tensor:
        """Runs the forward pass of the PCVRHyFormer model."""
        # 1. NS tokens: grouped projection
        user_ns = self.user_ns_tokenizer(
            inputs.user_int_feats,
            req_hod=inputs.req_hod,
            req_dow=inputs.req_dow,
            req_weekend=inputs.req_weekend,
        )   # (B, num_user_groups, D)
        item_ns = self.item_ns_tokenizer(inputs.item_int_feats)   # (B, num_item_groups, D)

        user_parts = [user_ns]
        if self.use_user_dense_tokens:
            user_parts.append(self.user_dense_tokenizer(inputs.user_dense_feats))
        elif self.use_ue_split:
            user_parts.append(self.ue_split_tokenizer(inputs.user_dense_feats))
        elif self.has_user_dense and not self.use_structured_dense_exact_v1:
            user_parts.append(
                F.silu(self.user_dense_proj(inputs.user_dense_feats)).unsqueeze(1)
            )
        if self.use_structured_dense_exact_v1:
            structured_user_tokens = self.structured_user_dense_encoder(
                inputs.user_dense_feats
            )
            user_parts.append(structured_user_tokens)
        if self.use_aligned_pair_tokenizer:
            pair_int, pair_dense, pair_missing = self._aligned_pair_inputs(inputs)
            aligned_pair_tok = self.aligned_pair_tokenizer(
                pair_int,
                pair_dense,
                pair_missing,
            )
            user_parts.append(aligned_pair_tok)

        item_parts = [item_ns]
        if self.use_item_dense_tokens:
            item_parts.append(self.item_dense_tokenizer(inputs.item_dense_feats))
        elif self.has_item_dense and not self.use_structured_dense_exact_v1:
            item_parts.append(
                F.silu(self.item_dense_proj(inputs.item_dense_feats)).unsqueeze(1)
            )
        if self.use_structured_dense_exact_v1:
            structured_item_tokens = self.structured_item_dense_encoder(
                inputs.item_dense_feats
            )
            item_parts.append(structured_item_tokens)

        # Item OOF dense token (optional)
        if self.has_item_oof_dense and inputs.item_oof_dense_feats is not None:
            oof_token = self.item_oof_dense_proj(inputs.item_oof_dense_feats)
            # Gate: blend OOF token with item dense fallback
            if len(item_parts) > 1:
                fallback = torch.cat(item_parts[1:], dim=1).mean(dim=1)
            else:
                fallback = torch.zeros_like(oof_token[:, 0, :])
            oof_feats = inputs.item_oof_dense_feats
            gate_input = oof_feats.new_zeros(oof_feats.shape[0], 3)
            # Index 3 = show_cnt_24h_log1p, last 2 = matched + confidence
            if oof_feats.shape[1] > 3:
                gate_input[:, 0] = oof_feats[:, 3]
            if oof_feats.shape[1] >= 2:
                gate_input[:, 1:] = oof_feats[:, -2:]
            gate = torch.sigmoid(self.item_oof_gate(gate_input))
            oof_blended = gate * oof_token + (1.0 - gate) * fallback.unsqueeze(1)
            item_parts.append(oof_blended)

        if self.use_structured_dense_exact_v1 and not self._structured_dense_shapes_logged:
            logging.info(
                "Structured dense first-forward shapes: user=%s item=%s",
                tuple(structured_user_tokens.shape),
                tuple(structured_item_tokens.shape),
            )
            self._structured_dense_shapes_logged = True

        # Global time token (optional)
        if self.use_global_time_token:
            gtok = self._build_global_time_token(inputs)
            user_parts.append(gtok)

        user_tokens = torch.cat(user_parts, dim=1)
        item_tokens = torch.cat(item_parts, dim=1)
        ns_tokens = torch.cat([user_tokens, item_tokens], dim=1)  # (B, num_ns, D)
        ns_tokens, user_tokens, item_tokens = self._apply_deep_feature_interaction(
            ns_tokens, user_tokens, item_tokens
        )

        # 2. Embed each sequence domain (dynamic)
        seq_tokens_list = []
        seq_masks_list = []
        gap_lookup = inputs.seq_gap_buckets if inputs.seq_gap_buckets else None
        float_lookup = inputs.seq_ts_float_feats if inputs.seq_ts_float_feats else None
        for domain in self.seq_domains:
            gap_ids = gap_lookup.get(domain) if gap_lookup is not None else None
            ts_float = float_lookup.get(domain) if float_lookup is not None else None
            tokens = self._embed_seq_domain(
                domain,
                inputs.seq_data[domain],
                self._seq_embs[domain], self._seq_proj[domain],
                self._seq_is_id[domain], self._seq_emb_index[domain],
                inputs.seq_time_buckets[domain],
                gap_bucket_ids=gap_ids,
                ts_float_feats=ts_float,
            )
            seq_tokens_list.append(tokens)
            mask = self._make_padding_mask(inputs.seq_lens[domain], inputs.seq_data[domain].shape[2])
            seq_masks_list.append(mask)

        seq_tokens_list = self._apply_seq_ns_din_fusion(
            seq_tokens_list,
            seq_masks_list,
            user_tokens,
            item_tokens,
            ns_tokens,
        )

        # 3. Generate independent Q tokens per sequence.
        if self.query_generator_type == 'uni_token':
            output = self._run_uni_token(
                user_tokens, item_tokens, ns_tokens,
                seq_tokens_list, seq_masks_list,
                apply_dropout=self.training,
            )
        elif self.query_generator_type in ('dual_q_uni', 'semilocal_dual_q_uni'):
            # DualQ generates Q tokens, then fed into UniToken backbone
            q_tokens_list = self._generate_dual_q_tokens(
                user_tokens, item_tokens, inputs, seq_masks_list
            )
            # Flatten per-seq Q tokens: (B, num_queries * num_sequences, D)
            dual_q_flat = torch.cat(q_tokens_list, dim=1)
            output = self._run_uni_token(
                user_tokens, item_tokens, ns_tokens,
                seq_tokens_list, seq_masks_list,
                apply_dropout=self.training,
                dual_q_tokens=dual_q_flat,
            )
        elif self.query_generator_type == 'domain_mem_semilocal':
            # MoT-inspired: DualQ + DomainMemory semi-local backbone
            q_tokens_list = self._generate_dual_q_tokens(
                user_tokens, item_tokens, inputs, seq_masks_list
            )
            dual_q_flat = torch.cat(q_tokens_list, dim=1)
            output = self._run_domain_mem_uni_token(
                user_tokens, item_tokens, ns_tokens,
                seq_tokens_list, seq_masks_list,
                apply_dropout=self.training,
                dual_q_tokens=dual_q_flat,
            )
        elif self.query_generator_type == 'dual_q':
            q_tokens_list = self._generate_dual_q_tokens(
                user_tokens, item_tokens, inputs, seq_masks_list
            )
            # 4. DualQ path: Q-only block stack (no NS tokens)
            output = self._run_dual_q_blocks(
                q_tokens_list, seq_tokens_list, seq_masks_list,
                apply_dropout=self.training,
                inputs=inputs,
            )
        elif self.query_generator_type == 'ns_attn_ui_cross':
            q_tokens_list = self.query_generator(
                ns_tokens=ns_tokens,
                seq_tokens_list=seq_tokens_list,
                seq_padding_masks=seq_masks_list,
                user_tokens=user_tokens,
                item_tokens=item_tokens,
            )
            output = self._run_multi_seq_blocks(
                q_tokens_list, ns_tokens, seq_tokens_list, seq_masks_list,
                apply_dropout=self.training,
                inputs=inputs,
            )
        else:
            item_query_tokens = item_tokens if self.deep_feature_interaction is not None else item_ns
            q_tokens_list = self.query_generator(
                ns_tokens, seq_tokens_list, seq_masks_list, item_ns_tokens=item_query_tokens
            )
            output = self._run_multi_seq_blocks(
                q_tokens_list, ns_tokens, seq_tokens_list, seq_masks_list,
                apply_dropout=self.training,
                inputs=inputs,
            )

        # 5. Classifier
        logits = self.clsfier(output)  # (B, action_num)
        return logits

    def _prepare_uni_sequences(
        self,
        seq_tokens_list: List[torch.Tensor],
        seq_masks_list: List[torch.Tensor],
    ) -> Tuple[List[torch.Tensor], List[torch.Tensor]]:
        """Keep recent tokens and compress the remaining tail into fixed bins."""
        prepared_tokens = []
        prepared_masks = []
        summary_count = self._uni_tail_summary_tokens

        for domain, tokens, mask in zip(
            self.seq_domains, seq_tokens_list, seq_masks_list
        ):
            B, L, D = tokens.shape
            keep_size = self._uni_seq_pool_sizes.get(
                domain, self._uni_seq_pool_size
            )
            prefix_len = min(keep_size, L)
            token_parts = [tokens[:, :prefix_len, :]]
            mask_parts = [mask[:, :prefix_len]]

            if summary_count > 0:
                tail_start = min(keep_size, L)
                tail_len = L - tail_start
                summaries = []
                summary_masks = []
                for summary_idx in range(summary_count):
                    start = tail_start + tail_len * summary_idx // summary_count
                    end = tail_start + tail_len * (summary_idx + 1) // summary_count
                    if end <= start:
                        summaries.append(tokens.new_zeros(B, 1, D))
                        summary_masks.append(
                            torch.ones(B, 1, dtype=torch.bool, device=tokens.device)
                        )
                        continue

                    chunk_tokens = tokens[:, start:end, :]
                    chunk_valid = ~mask[:, start:end]
                    valid_weights = chunk_valid.unsqueeze(-1).to(tokens.dtype)
                    valid_count = valid_weights.sum(dim=1, keepdim=True)
                    summary = (
                        (chunk_tokens * valid_weights).sum(dim=1, keepdim=True)
                        / valid_count.clamp_min(1.0)
                    )
                    summaries.append(summary)
                    summary_masks.append(~chunk_valid.any(dim=1, keepdim=True))

                token_parts.append(torch.cat(summaries, dim=1))
                mask_parts.append(torch.cat(summary_masks, dim=1))

            prepared_tokens.append(torch.cat(token_parts, dim=1))
            prepared_masks.append(torch.cat(mask_parts, dim=1))

        return prepared_tokens, prepared_masks

    def _run_uni_token(
        self,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
        ns_tokens: torch.Tensor,
        seq_tokens_list: list,
        seq_masks_list: list,
        apply_dropout: bool = True,
        dual_q_tokens: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """Run UniToken Memory-Mixer backbone."""
        if apply_dropout:
            ns_tokens = self.emb_dropout(ns_tokens)
            seq_tokens_list = [self.emb_dropout(s) for s in seq_tokens_list]

        B = ns_tokens.shape[0]
        device = ns_tokens.device

        pooled_seq_list, pooled_mask_list = self._prepare_uni_sequences(
            seq_tokens_list, seq_masks_list,
        )

        # Build unified token sequence
        all_tokens = [ns_tokens]
        all_type_ids = []
        num_user = user_tokens.shape[1]
        num_item = item_tokens.shape[1]
        all_type_ids.append(
            torch.full((B, num_user), TOKEN_TYPE_USER, dtype=torch.long, device=device)
        )
        all_type_ids.append(
            torch.full((B, num_item), TOKEN_TYPE_ITEM, dtype=torch.long, device=device)
        )
        for i, (domain, tokens) in enumerate(zip(self.seq_domains, pooled_seq_list)):
            all_tokens.append(tokens)
            type_id = _SEQ_DOMAIN_TO_TYPE.get(domain, TOKEN_TYPE_SEQ_A + i)
            all_type_ids.append(
                torch.full((B, tokens.shape[1]), type_id, dtype=torch.long, device=device)
            )

        # DualQ + UniToken combined: add DualQ query tokens as additional tokens
        num_q = 0
        if dual_q_tokens is not None:
            dual_q_tokens = dual_q_tokens.to(device)
            if apply_dropout:
                dual_q_tokens = self.emb_dropout(dual_q_tokens)
            all_tokens.append(dual_q_tokens)
            num_q = dual_q_tokens.shape[1]
            all_type_ids.append(
                torch.full((B, num_q), TOKEN_TYPE_DUAL_Q, dtype=torch.long, device=device)
            )

        unified_tokens = torch.cat(all_tokens, dim=1)
        unified_type_ids = torch.cat(all_type_ids, dim=1)
        ns_mask = torch.zeros(B, ns_tokens.shape[1], dtype=torch.bool, device=device)
        unified_mask = torch.cat([ns_mask] + pooled_mask_list, dim=1)
        # DualQ tokens have no padding (all valid)
        if dual_q_tokens is not None:
            q_mask = torch.zeros(B, num_q, dtype=torch.bool, device=device)
            unified_mask = torch.cat([unified_mask, q_mask], dim=1)

        # Run backbone
        final_tokens, final_type_ids = self.uni_backbone(
            unified_tokens, unified_type_ids, unified_mask,
        )

        # Split out memory and item tokens for readout
        M = self.uni_backbone.num_memory_tokens
        memory_out = final_tokens[:, :M, :]
        item_start = M + num_user
        item_out = final_tokens[:, item_start:item_start + num_item, :]

        output = self.uni_readout(item_out, final_tokens, memory_out)
        return output

    def _run_domain_mem_uni_token(
        self,
        user_tokens: torch.Tensor,
        item_tokens: torch.Tensor,
        ns_tokens: torch.Tensor,
        seq_tokens_list: list,
        seq_masks_list: list,
        apply_dropout: bool = True,
        dual_q_tokens: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """Run DomainMemorySemiLocalBackbone with per-domain memory tokens."""
        if dual_q_tokens is None:
            raise ValueError("domain_mem_semilocal requires DualQ tokens")

        if apply_dropout:
            ns_tokens = self.emb_dropout(ns_tokens)
            seq_tokens_list = [self.emb_dropout(s) for s in seq_tokens_list]

        B = ns_tokens.shape[0]
        device = ns_tokens.device

        pooled_seq_list, pooled_mask_list = self._prepare_uni_sequences(
            seq_tokens_list, seq_masks_list,
        )

        # Build non-memory tokens in the fixed order:
        # [DUALQ] [USER] [ITEM] [SEQ_A] ... [SEQ_D].
        all_tokens = []
        all_type_ids = []
        all_topology_ids = []
        num_user = user_tokens.shape[1]
        num_item = item_tokens.shape[1]

        dual_q_tokens = dual_q_tokens.to(device)
        if apply_dropout:
            dual_q_tokens = self.emb_dropout(dual_q_tokens)
        num_q = dual_q_tokens.shape[1]
        all_tokens.append(dual_q_tokens)
        all_type_ids.append(
            torch.full((B, num_q), TOKEN_TYPE_DUAL_Q, dtype=torch.long, device=device)
        )
        if num_q % len(self.seq_domains) != 0:
            raise ValueError(
                "DualQ token count must split evenly across sequence domains"
            )
        q_per_domain = num_q // len(self.seq_domains)
        all_topology_ids.append(torch.cat([
            torch.full(
                (B, q_per_domain),
                _SEQ_DOMAIN_TO_DUAL_Q_TOPOLOGY[domain],
                dtype=torch.long,
                device=device,
            )
            for domain in self.seq_domains
        ], dim=1))

        all_tokens.append(ns_tokens)
        user_type_ids = torch.full(
            (B, num_user), TOKEN_TYPE_USER, dtype=torch.long, device=device
        )
        item_type_ids = torch.full(
            (B, num_item), TOKEN_TYPE_ITEM, dtype=torch.long, device=device
        )
        all_type_ids.extend([user_type_ids, item_type_ids])
        all_topology_ids.extend([user_type_ids, item_type_ids])
        for i, (domain, tokens) in enumerate(zip(self.seq_domains, pooled_seq_list)):
            all_tokens.append(tokens)
            type_id = _SEQ_DOMAIN_TO_TYPE.get(domain, TOKEN_TYPE_SEQ_A + i)
            domain_type_ids = torch.full(
                (B, tokens.shape[1]), type_id, dtype=torch.long, device=device
            )
            all_type_ids.append(domain_type_ids)
            all_topology_ids.append(domain_type_ids)

        unified_tokens = torch.cat(all_tokens, dim=1)
        unified_type_ids = torch.cat(all_type_ids, dim=1)
        unified_topology_ids = torch.cat(all_topology_ids, dim=1)
        q_mask = torch.zeros(B, num_q, dtype=torch.bool, device=device)
        ns_mask = torch.zeros(B, ns_tokens.shape[1], dtype=torch.bool, device=device)
        unified_mask = torch.cat([q_mask, ns_mask] + pooled_mask_list, dim=1)

        # Run DomainMemory backbone
        final_tokens, final_type_ids = self.uni_backbone(
            unified_tokens,
            unified_type_ids,
            unified_mask,
            topology_ids=unified_topology_ids,
        )

        # Final layout:
        # [global_mem | domain_mem_a | ... | domain_mem_d |
        #  dual_q | user | item | seq_a | ... | seq_d]
        backbone = self.uni_backbone
        M_global = backbone.num_memory_tokens
        M_domain = backbone.num_domain_memory_tokens

        # Global memory
        memory_out = final_tokens[:, :M_global, :]

        # Domain memory tokens
        domain_memory_list = []
        offset = M_global
        for _ in self.seq_domains:
            dm = final_tokens[:, offset:offset + M_domain, :]
            domain_memory_list.append(dm)
            offset += M_domain

        dual_q_out = final_tokens[:, offset:offset + num_q, :]
        item_start = offset + num_q + num_user
        item_out = final_tokens[:, item_start:item_start + num_item, :]

        readout_parts = [
            dual_q_out.mean(dim=1),
            item_out.mean(dim=1),
            memory_out.mean(dim=1),
        ]
        readout_parts.extend(dm.mean(dim=1) for dm in domain_memory_list)
        return torch.cat(readout_parts, dim=-1)

    def predict(self, inputs: ModelInput) -> Tuple[torch.Tensor, torch.Tensor]:
        """Runs inference without dropout, returning both logits and embeddings."""
        # Reuses forward logic but without dropout
        user_ns = self.user_ns_tokenizer(
            inputs.user_int_feats,
            req_hod=inputs.req_hod,
            req_dow=inputs.req_dow,
            req_weekend=inputs.req_weekend,
        )
        item_ns = self.item_ns_tokenizer(inputs.item_int_feats)

        user_parts = [user_ns]
        if self.use_user_dense_tokens:
            user_parts.append(self.user_dense_tokenizer(inputs.user_dense_feats))
        elif self.use_ue_split:
            user_parts.append(self.ue_split_tokenizer(inputs.user_dense_feats))
        elif self.has_user_dense and not self.use_structured_dense_exact_v1:
            user_parts.append(
                F.silu(self.user_dense_proj(inputs.user_dense_feats)).unsqueeze(1)
            )
        if self.use_structured_dense_exact_v1:
            user_parts.append(
                self.structured_user_dense_encoder(inputs.user_dense_feats)
            )
        if self.use_aligned_pair_tokenizer:
            pair_int, pair_dense, pair_missing = self._aligned_pair_inputs(inputs)
            aligned_pair_tok = self.aligned_pair_tokenizer(
                pair_int,
                pair_dense,
                pair_missing,
            )
            user_parts.append(aligned_pair_tok)

        item_parts = [item_ns]
        if self.use_item_dense_tokens:
            item_parts.append(self.item_dense_tokenizer(inputs.item_dense_feats))
        elif self.has_item_dense and not self.use_structured_dense_exact_v1:
            item_parts.append(
                F.silu(self.item_dense_proj(inputs.item_dense_feats)).unsqueeze(1)
            )
        if self.use_structured_dense_exact_v1:
            item_parts.append(
                self.structured_item_dense_encoder(inputs.item_dense_feats)
            )

        # Item OOF dense token (optional)
        if self.has_item_oof_dense and inputs.item_oof_dense_feats is not None:
            oof_token = self.item_oof_dense_proj(inputs.item_oof_dense_feats)
            if len(item_parts) > 1:
                fallback = torch.cat(item_parts[1:], dim=1).mean(dim=1)
            else:
                fallback = torch.zeros_like(oof_token[:, 0, :])
            oof_feats = inputs.item_oof_dense_feats
            gate_input = oof_feats.new_zeros(oof_feats.shape[0], 3)
            if oof_feats.shape[1] > 3:
                gate_input[:, 0] = oof_feats[:, 3]
            if oof_feats.shape[1] >= 2:
                gate_input[:, 1:] = oof_feats[:, -2:]
            gate = torch.sigmoid(self.item_oof_gate(gate_input))
            oof_blended = gate * oof_token + (1.0 - gate) * fallback.unsqueeze(1)
            item_parts.append(oof_blended)

        # Global time token (optional)
        if self.use_global_time_token:
            gtok = self._build_global_time_token(inputs)
            user_parts.append(gtok)

        user_tokens = torch.cat(user_parts, dim=1)
        item_tokens = torch.cat(item_parts, dim=1)
        ns_tokens = torch.cat([user_tokens, item_tokens], dim=1)
        ns_tokens, user_tokens, item_tokens = self._apply_deep_feature_interaction(
            ns_tokens, user_tokens, item_tokens
        )

        seq_tokens_list = []
        seq_masks_list = []
        gap_lookup = inputs.seq_gap_buckets if inputs.seq_gap_buckets else None
        float_lookup = inputs.seq_ts_float_feats if inputs.seq_ts_float_feats else None
        for domain in self.seq_domains:
            gap_ids = gap_lookup.get(domain) if gap_lookup is not None else None
            ts_float = float_lookup.get(domain) if float_lookup is not None else None
            tokens = self._embed_seq_domain(
                domain,
                inputs.seq_data[domain],
                self._seq_embs[domain], self._seq_proj[domain],
                self._seq_is_id[domain], self._seq_emb_index[domain],
                inputs.seq_time_buckets[domain],
                gap_bucket_ids=gap_ids,
                ts_float_feats=ts_float,
            )
            seq_tokens_list.append(tokens)
            mask = self._make_padding_mask(inputs.seq_lens[domain], inputs.seq_data[domain].shape[2])
            seq_masks_list.append(mask)

        seq_tokens_list = self._apply_seq_ns_din_fusion(
            seq_tokens_list,
            seq_masks_list,
            user_tokens,
            item_tokens,
            ns_tokens,
        )

        if self.query_generator_type == 'uni_token':
            output = self._run_uni_token(
                user_tokens, item_tokens, ns_tokens,
                seq_tokens_list, seq_masks_list,
                apply_dropout=False,
            )
        elif self.query_generator_type in ('dual_q_uni', 'semilocal_dual_q_uni'):
            q_tokens_list = self._generate_dual_q_tokens(
                user_tokens, item_tokens, inputs, seq_masks_list
            )
            dual_q_flat = torch.cat(q_tokens_list, dim=1)
            output = self._run_uni_token(
                user_tokens, item_tokens, ns_tokens,
                seq_tokens_list, seq_masks_list,
                apply_dropout=False,
                dual_q_tokens=dual_q_flat,
            )
        elif self.query_generator_type == 'domain_mem_semilocal':
            q_tokens_list = self._generate_dual_q_tokens(
                user_tokens, item_tokens, inputs, seq_masks_list
            )
            dual_q_flat = torch.cat(q_tokens_list, dim=1)
            output = self._run_domain_mem_uni_token(
                user_tokens, item_tokens, ns_tokens,
                seq_tokens_list, seq_masks_list,
                apply_dropout=False,
                dual_q_tokens=dual_q_flat,
            )
        elif self.query_generator_type == 'dual_q':
            q_tokens_list = self._generate_dual_q_tokens(
                user_tokens, item_tokens, inputs, seq_masks_list
            )
            output = self._run_dual_q_blocks(
                q_tokens_list, seq_tokens_list, seq_masks_list,
                apply_dropout=False,
                inputs=inputs,
            )
        elif self.query_generator_type == 'ns_attn_ui_cross':
            q_tokens_list = self.query_generator(
                ns_tokens=ns_tokens,
                seq_tokens_list=seq_tokens_list,
                seq_padding_masks=seq_masks_list,
                user_tokens=user_tokens,
                item_tokens=item_tokens,
            )
            output = self._run_multi_seq_blocks(
                q_tokens_list, ns_tokens, seq_tokens_list, seq_masks_list,
                apply_dropout=False,
                inputs=inputs,
            )
        else:
            item_query_tokens = item_tokens if self.deep_feature_interaction is not None else item_ns
            q_tokens_list = self.query_generator(
                ns_tokens, seq_tokens_list, seq_masks_list, item_ns_tokens=item_query_tokens
            )
            output = self._run_multi_seq_blocks(
                q_tokens_list, ns_tokens, seq_tokens_list, seq_masks_list,
                apply_dropout=False,
                inputs=inputs,
            )

        logits = self.clsfier(output)
        return logits, output


# Backward-compatible names used by the refactored root entry points/tools.
FeatureBundle = ModelInput
CvrFusionModel = PCVRHyFormer

