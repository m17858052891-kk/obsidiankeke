---
type: "实验假设"
status: "待设计"
created: 2026-12-10
paper_id: "arxiv:2612.12939"
experiment_id: "experiment:MemoryLengthAwareStatePruning:first-validation"
local_validation: "未运行"
---

# MemoryLengthAwareStatePruning：首个验证

来源方法：[[研究前沿/Scaling up 与效率/02-可复用方法卡/MemoryLengthAwareStatePruning-机制与接入]]。原文：[[研究前沿/Scaling up 与效率/01-论文原文与精读/MemoryLengthAwareStatePruning/精读]]。

## 假设与对照

**假设。** 压缩长序列状态时，短窗口的重要性评分是否误删长期记忆？

**最小对照。** 同冻结模型固定总状态、最小头容量和校准token数，比较均匀/Fisher/校正Fisher及长校准参照；测长延迟检索、logloss、P95延迟和显存；只有短期指标好而长程退化则否定。 数据与预算待确认；本地未运行。

该设计为迁移假设，论文数值不计作本地实验结果。

## 执行条件

- 目标模型或策略：长序列线性注意力压缩与容量分配，需先确认序列模型结构匹配。
- 最小改动、基线与失败判据：同冻结模型固定总状态、最小头容量和校准token数，比较均匀/Fisher/校正Fisher及长校准参照；测长延迟检索、logloss、P95延迟和显存；只有短期指标好而长程退化则否定。 数据与预算待确认；本地未运行。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
