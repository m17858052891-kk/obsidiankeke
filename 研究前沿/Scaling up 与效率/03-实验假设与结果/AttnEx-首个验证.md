---
type: "实验假设"
status: "待设计"
created: 2026-12-03
paper_id: "arxiv:2612.01233"
experiment_id: "attnex-first-test"
local_validation: "未运行"
---

# AttnEx：首个验证

来源方法：[[研究前沿/Scaling up 与效率/02-可复用方法卡/AttnEx-机制与接入]]。原文：[[研究前沿/Scaling up 与效率/01-论文原文与精读/AttnEx/精读]]。

## 假设与对照

储备复杂工业模型的indexer预算分配与exact筛选工程。首验同top-k/同score，先仅换streamingkernel确认索引完全一致，再加入分层head重训；对照uniform相同head总数，报告质量与TTFT、workspace/KV容量，若仅增workspace就更快则按内存SLO取舍。

新长度/域做coverage和任务双检验，加入score大量ties与bufferoverflow以验证回退；完整服务测TPOT、并发和通信，不能用单kernel速度替代总吞吐。本地实验未运行。

## 执行条件

- 目标模型或策略：稀疏注意力索引器的分层计算预算与精确 top-k kernel
- 最小改动、基线与失败判据：储备复杂工业模型的indexer预算分配与exact筛选工程。首验同top-k/同score，先仅换streamingkernel确认索引完全一致，再加入分层head重训；对照uniform相同head总数，报告质量与TTFT、workspace/KV容量，若仅增workspace就更快则按内存SLO取舍。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
