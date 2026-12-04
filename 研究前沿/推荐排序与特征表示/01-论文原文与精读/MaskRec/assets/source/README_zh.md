# TAAC2026 CVR Experiments

TAAC 2026 学术赛道 **初赛第1名** / **复赛第17名** 提交。

**[English Version](./README_en.md)**

---

## 实验分数

| 实验 | 阶段 | Valid AUC | Test AUC |
|---:|:---:|:---:|:---:|
| **round2best** | 复赛 | **0.842206** | **0.835598** |
| **MaskRec / unibackbone** | 复赛 | **0.841253** | **0.834640** |
| round1best | 初赛（第1名） | - | 0.835843 |
| Baseline | - | - | ~0.8111 |

---

## 项目概述

本仓库包含 TAAC2026 点击后转化率预测（CVR）任务的实验代码，主要包括 `round1best`、`round2best` 和 `taac_round2_unibackbone` 三类配置。

其中，`round1best` 对应初赛阶段模型，`round2best` 汇总复赛阶段的主要特征工程、序列建模与优化设计，`taac_round2_unibackbone` 对应论文中的 **MaskRec**，即一个面向特征交互与多域序列建模的 topology-masked unified token backbone。

整体代码建立在竞赛阶段的 RankMixer/HyFormer 特征处理与序列建模基础上，并进一步探索 DualQ、结构化 dense tokenization、时间建模、ID-frequency buckets、memory tokens 与 TopoMask Attention 等设计。

---

## 实验配置

### 1. round1best（初赛版本）

第一轮比赛模型，使用标准 Transformer 序列编码。Test AUC 为 **0.835843**。

#### 运行

```bash
cd taac_experiments/round1best
bash run.sh
```

---

### 2. round2best（复赛最佳版本）

第二轮优化模型，包含 SwiGLU 编码器、结构化 dense 特征处理、ID 频率分桶、时间建模与 DualQ 等竞赛阶段设计。**Valid AUC 0.842206，Test AUC 0.835598**。

#### 关键配置

| 项目 | round2best |
|---|---|
| `d_model` | **192** |
| `num_queries` | **6** |
| `num_hyformer_blocks` | **2** |
| `seq_encoder_type` | **swiglu** |
| `user_ns_tokens` | **14** |
| `item_ns_tokens` | **3** |
| Learning Rate | **4.83e-4** |
| Batch Size | **576** |
| EMA | **ema_decay=0.999** |
| AMP | **bf16** |

#### 核心改进

- **SwiGLU Encoder**：使用门控前馈结构增强序列表征能力
- **ID-Frequency Buckets**：根据训练集中的 ID 出现频次构造频率感知表示
- **Field-wise Dense Tokenization**：按照 schema-defined field 分别处理 item dense 特征
- **Structured Dense Features**：保留异构 dense 特征内部结构，避免全部压缩为单一表示
- **Item-Dense Field-129 Split**：将 128 维主体表示与标量统计量拆分为独立 token
- **DualQ**：通过用户侧与候选物品侧双向条件交互构造 candidate-conditioned query tokens
- **Global-Time Token**：引入请求级绝对与周期时间上下文
- **Sequence Time-Gap Features**：通过离散 gap bucket 与 domain-specific gate 注入序列时间间隔信息
- **Time-Decay Summary**：构造具有时间衰减权重的行为序列摘要
- **Candidate-Aware Query Bias**：引入候选物品相关的序列聚合信号
- **Weighted Residual Gated Pair Pooling**：增强 pairwise user-item 特征聚合
- **EMA**：通过指数移动平均稳定验证与推理阶段参数

#### 运行

```bash
cd taac_experiments/round2best
bash run.sh
```

---

### 3. taac_round2_unibackbone（MaskRec）

**MaskRec：Topology-Masked Unified Backbone for Joint Feature Interaction and Multi-Domain Sequence Modeling**。该版本对应论文中的统一建模架构，将异构非序列特征、多域行为序列、上下文信号、增强 query tokens 与 memory tokens 统一组织到共享 token 空间中，并通过 **TopoMask Attention** 显式约束不同 token 组之间的信息流。**Valid AUC 0.841253，Test AUC 0.834640**。

#### 整体架构

<p align="center">
  <img src="./fig/fig1.svg" alt="MaskRec overall architecture" width="95%">
</p>

MaskRec 首先将非序列特征、多域行为序列和上下文信号转换为统一 token 表示。与此同时，DualQ 从用户侧、候选物品侧与上下文信息中构造交互增强 query tokens。随后，所有输入派生 token 与可学习 memory tokens 被组织到统一 token 空间中，并通过堆叠的 MaskRec blocks 进行联合建模。

MaskRec 引入两类可学习 memory tokens：

- **Global Memory Tokens**：作为全局聚合节点，从整个 token 空间收集信息
- **Domain-level Memory Tokens**：与各行为域对应，用于聚合域内序列信息

在统一骨干中，**TopoMask Attention** 根据不同信息源的结构差异与建模需求，选择性开放或阻断 token 级 query-key 连接，从而在保留源内结构的同时，实现受控跨源交互。

#### DualQ：双路径交互式 Query 生成

<p align="center">
  <img src="./fig/fig2.svg" alt="DualQ module" width="95%">
</p>

MaskRec 在统一骨干之前引入 **DualQ**。设用户侧、候选物品侧和上下文 token banks 分别为 \(U\)、\(I\) 和 \(C\)。DualQ 首先执行双向 cross-attention：

- 用户侧 token 以 \(U\) 为 Query，以 \([I;C]\) 为 Key/Value
- 候选物品侧 token 以 \(I\) 为 Query，以 \([U;C]\) 为 Key/Value

得到的双向条件表示随后通过不对称 attentive pooling heads 生成用户侧与物品侧交互 query tokens，并拼接形成 base interaction query bank。之后，根据不同行为域条件生成 domain-aware query tokens。

这里的 query token 是进入统一骨干前构造的交互增强 token，并非注意力计算内部的 Query 向量。

#### 关键配置

| 项目 | taac_round2_unibackbone |
|---|---|
| `d_model` | **192** |
| `num_queries` | **6** |
| `num_memory_tokens` | **32** |
| `num_domain_memory_tokens` | **8** |
| 行为域 | **seq_a / seq_b / seq_c / seq_d** |
| Query 生成 | **DualQ** |
| 统一骨干 | **MaskRec blocks** |
| 注意力路由 | **TopoMask Attention** |

#### 核心设计

- **Unified Token Space**：统一组织非序列特征、上下文、多域行为序列、query tokens 与 memory tokens
- **Global Memory Tokens**：聚合整个 token 空间中的全局信息
- **Domain-level Memory Tokens**：聚合各行为域内部的序列信息
- **TopoMask Attention**：通过结构化 attention mask 显式控制 token 级 query-key 连接
- **DualQ**：通过用户侧与候选物品侧的双向条件交互构造 candidate-conditioned query tokens
- **Source-local Modeling**：保留不同信息源与行为域内部的结构建模
- **Controlled Cross-source Interaction**：在统一空间中实现受控跨源交互，避免无约束全连接注意力
- **Structured Dense Features**：保留异构 dense 特征的结构化表示

#### 运行

```bash
cd taac_experiments/taac_round2_unibackbone
bash run_domain_mem_semilocal.sh
```

---

## 环境要求

- Python 3.8+
- PyTorch 2.0+ with CUDA support
- NVIDIA CUDA Toolkit
- 支持 bfloat16 的 GPU（推荐）

安装 PyTorch 示例：

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

---

## 训练说明

所有实验支持单 GPU 和多 GPU 训练。

### 单 GPU

```bash
bash run.sh
```

### 多 GPU（DDP）

```bash
CUDA_VISIBLE_DEVICES=0,1,2 bash run.sh
```

### 关键训练特性

- **Mixed Precision**：bfloat16，`--use_amp --amp_dtype bfloat16`
- **Torch Compile**：支持 `--use_compile --compile_mode reduce-overhead`
- **EMA**：指数移动平均，典型 decay 为 0.999
- **Early Stopping**：支持基于 validation AUC 的早停
- **Distributed Training**：通过 `torchrun` 支持多 GPU DDP
- **Schema Sidecars**：训练与推理共享 schema/config 配置
- **Parquet Loading**：支持大规模竞赛数据分片读取

---

## 仓库结构

```text
.
├── fig/
│   ├── fig1.svg                     # MaskRec overall architecture
│   └── fig2.svg                     # DualQ module
├── taac_experiments/
│   ├── round1best/                  # 初赛版本
│   │   ├── model.py
│   │   ├── dataset.py
│   │   ├── train.py
│   │   ├── trainer.py
│   │   ├── utils.py
│   │   ├── run.sh
│   │   └── infer*.py
│   ├── round2best/                  # 复赛最佳版本
│   │   ├── model.py
│   │   ├── dataset.py
│   │   ├── train.py
│   │   ├── trainer.py
│   │   ├── utils.py
│   │   ├── run.sh
│   │   └── infer*.py
│   └── taac_round2_unibackbone/     # MaskRec / topology-masked unified backbone
│       ├── model.py
│       ├── dataset.py
│       ├── train.py
│       ├── trainer.py
│       ├── utils.py
│       ├── ns_groups.json
│       ├── item_oof_feature_engineering.py
│       └── run_domain_mem_semilocal.sh
├── README.md
├── README_en.md
└── README_zh.md
```

---

## License

MIT License
