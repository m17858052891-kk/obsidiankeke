---
type: "实验假设"
status: "待设计"
created: 2026-12-07
paper_id: "arxiv:2607.21101"
experiment_id: "experiment:TemporalColdItemReachability:first-validation"
local_validation: "未运行"
---

# TemporalColdItemReachability：首个验证

来源方法：[[研究前沿/司乘行为序列建模/02-可复用方法卡/TemporalColdItemReachability-机制与接入]]。原文：[[研究前沿/司乘行为序列建模/01-论文原文与精读/TemporalColdItemReachability/精读]]。

## 假设与对照

**假设。** 知道所有语义token是否就能生成新的候选组合？

**最小对照。** 在打分时可见的候选库做时间回放，按item/token/prefix冷度分层，并保持相同候选预算比较生成和内容scorer；oracle前缀只定位瓶颈，若新候选不可达则保留打分/检索补路。 预算待确认；本地未运行。

该设计为迁移假设，论文数值不计作本地实验结果。

## 执行条件

- 目标模型或策略：新司机/新选项候选的生成召回评估及序列模型选型。
- 最小改动、基线与失败判据：在打分时可见的候选库做时间回放，按item/token/prefix冷度分层，并保持相同候选预算比较生成和内容scorer；oracle前缀只定位瓶颈，若新候选不可达则保留打分/检索补路。 预算待确认；本地未运行。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
