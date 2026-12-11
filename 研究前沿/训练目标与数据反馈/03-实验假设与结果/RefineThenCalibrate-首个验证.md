---
type: "实验假设"
status: "待设计"
created: 2026-12-07
paper_id: "arxiv:2501.19195"
experiment_id: "experiment:RefineThenCalibrate:first-validation"
local_validation: "未运行"
---

# RefineThenCalibrate：首个验证

来源方法：[[研究前沿/训练目标与数据反馈/02-可复用方法卡/RefineThenCalibrate-机制与接入]]。原文：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/RefineThenCalibrate/精读]]。

## 假设与对照

**假设。** 最优原始logloss的训练轮次是否也是校准后最优？

**最小对照。** 复用已存checkpoint和logits，按时间分选模/校准/封存测试，对比原始logloss、Brier、TS后logloss选模；评时外logloss、校准、分组/预算决策，若只验证集变好则否决。 预算待确认；本地未运行。

该设计为迁移假设，论文数值不计作本地实验结果。

## 执行条件

- 目标模型或策略：接受率/履约概率模型的checkpoint选择与校准。
- 最小改动、基线与失败判据：复用已存checkpoint和logits，按时间分选模/校准/封存测试，对比原始logloss、Brier、TS后logloss选模；评时外logloss、校准、分组/预算决策，若只验证集变好则否决。 预算待确认；本地未运行。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
