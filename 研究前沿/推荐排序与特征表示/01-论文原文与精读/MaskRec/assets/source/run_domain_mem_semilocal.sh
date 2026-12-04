#!/bin/bash
# DomainMemory SemiLocal UniToken: MoT-inspired per-domain memory tokens
# Key ideas:
#   - Each seq domain (a/b/c/d) has its own memory slots
#   - Global memory + domain memory → hierarchical fusion
#   - Semi-local attention: seq tokens attend local window + domain memory + global memory
#   - Domain-aware DualQ and non-seq tokens attend each other + memory + recent seq
#   - Per-domain recent budgets + four masked-mean tail summaries preserve older history
# Note: this experiment uses a dense SDPA mask to test topology, not a custom
# block-sparse kernel, so it does not claim the paper's linear-time speedup.
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
export PYTHONPATH="${SCRIPT_DIR}:${PYTHONPATH:-}"
VALID_RATIO=0.1

if [[ -n "${CUDA_VISIBLE_DEVICES:-}" ]]; then
  if [[ -z "${CUDA_VISIBLE_DEVICES// /}" ]]; then NGPUS=0; else NGPUS=$(echo "${CUDA_VISIBLE_DEVICES}" | tr ',' '\n' | awk 'NF{c++} END{print c+0}'); fi
elif command -v nvidia-smi &> /dev/null; then NGPUS=$(nvidia-smi -L 2>/dev/null | wc -l); else NGPUS=0; fi
echo "Using ${NGPUS} GPU(s)"

TRAIN_ARGS=(
    --seed 7789 --batch_size 576 --lr 1e-4 --num_epochs 999 --patience 1
    --num_workers 16 --valid_num_workers 6 --buffer_batches 8
    --d_model 192 --num_queries 6 --num_hyformer_blocks 2 --num_heads 4 --hidden_mult 4
    --use_amp --amp_dtype bfloat16
    --use_compile --compile_mode reduce-overhead --disable_compile_cudagraphs
    --ns_groups_json "${SCRIPT_DIR}/ns_groups.json" --ns_tokenizer_type rankmixer
    --seq_encoder_type swiglu --user_ns_tokens 5 --item_ns_tokens 4
    --use_req_time --req_time_parts hod,dow,weekend
    --user_dense_fids 61,62,63,64,65,66,87,89,90,91,118,120,121,123,130,131,132
    --item_dense_fids 124,127,128,129 --query_pool_type multi --recent_k 5
    --user_dense_token_groups "61|120,123,132" --item_dense_token_groups "127|124,129"
    --item_dense_log_fids 129 --use_structured_dense_exact_v1
    --seq_max_lens seq_a:512,seq_b:256,seq_c:512,seq_d:768
    --use_aligned_pair_tokenizer --aligned_pair_fids 62,63,64,65,66,89,90,91,118,121 --aligned_pair_tokens 4
    --query_generator_type domain_mem_semilocal
    --num_memory_tokens 32
    --num_domain_memory_tokens 8
    --semilocal_local_window 8
    --semilocal_recent_window 32
    --uni_adapter_rank 16
    --uni_seq_pool_size 96
    --uni_seq_pool_sizes seq_a:96,seq_b:64,seq_c:96,seq_d:128
    --uni_tail_summary_tokens 4
    --feature_semantics_version 2 --legacy_fids 48,49,50,58,59,60,80,82,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110 --emb_skip_threshold 1000000 --valid_ratio "${VALID_RATIO}"
    --use_seq_gap_buckets --use_time_gap_domain_gates --use_global_time_token
    --use_fid87_token_residual --use_time_decay_summary
    --use_id_freq_buckets --id_freq_num_buckets 8 --id_freq_max_vocab 500000
    --use_item_oof_dense --item_oof_num_folds 5 --item_oof_smoothing_alpha 100 --item_oof_dropout 0.35
    --reinit_sparse_after_epoch 1 --reinit_cardinality_threshold 0
    --sparse_reinit_every_n_epochs 1 --sparse_reinit_components all
    --sparse_reinit_mode center_noise --sparse_reinit_noise_std 1e-5 --sparse_reinit_keep_ratio 0.0
    --sparse_adagrad_state_mode global_median --sparse_reinit_acc_scale 1.0 --sparse_empty_acc_policy error
)

if [[ "${NGPUS}" -gt 1 ]]; then
  torchrun --standalone --nproc_per_node="${NGPUS}" "${SCRIPT_DIR}/train.py" "${TRAIN_ARGS[@]}" "$@"
else
  python3 -u "${SCRIPT_DIR}/train.py" "${TRAIN_ARGS[@]}" "$@"
fi

