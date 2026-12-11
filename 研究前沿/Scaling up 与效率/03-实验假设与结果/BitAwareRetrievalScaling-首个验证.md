---
type: "实验假设"
status: "待设计"
created: 2026-12-07
paper_id: "arxiv:2612.05551"
experiment_id: "experiment:BitAwareRetrievalScaling:first-validation"
local_validation: "未运行"
---

# BitAwareRetrievalScaling：首个验证

来源方法：[[研究前沿/Scaling up 与效率/02-可复用方法卡/BitAwareRetrievalScaling-机制与接入]]。原文：[[研究前沿/Scaling up 与效率/01-论文原文与精读/BitAwareRetrievalScaling/精读]]。

## 假设与对照

**假设。** 召回embedding该扩维还是提高存储精度？

**最小对照。** 同一编码器和候选库扫维数×bit，严格记payload/索引元数据/训练成本；留出新时间/城市做near-tie翻转、Recall/P99和预算regret验证。预算待确认，未运行。

该设计为迁移假设，论文数值不计作本地实验结果。

## 执行条件

- 目标模型或策略：候选召回/序列压缩表征的scaling与量化。
- 最小改动、基线与失败判据：同一编码器和候选库扫维数×bit，严格记payload/索引元数据/训练成本；留出新时间/城市做near-tie翻转、Recall/P99和预算regret验证。预算待确认，未运行。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
