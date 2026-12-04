---
type: "实验假设"
status: "待设计"
created: 2026-12-02
paper_id: "arxiv:2611.39843"
experiment_id: "experiment:fork-preference-distillation:first-validation"
local_validation: "未运行"
---

# fork-preference-distillation：首个验证

来源方法：[[研究前沿/训练目标与数据反馈/02-可复用方法卡/fork-preference-distillation-机制与接入]]。原文：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/fork-preference-distillation/精读]]。

## 假设与对照

状态：**未运行**。以下是研究建议，不是已复现结果或线上结论。

从公开小学生、一个强教师与冻结自foil开始，等tokens和等时间两种预算分别对比OPD、硬标签fork、软标签fork、随机位置pair。锁定验证选λ与测试检查点，记录低概率强教师token恢复、分数、截断、重复、总教师/foil前向与端到端时间。若收益只因更多算力或测试挑checkpoint，不扩大。

## 执行条件

- 目标模型或策略：为低概率正确候选补充密集训练反馈
- 最小改动、基线与失败判据：从公开小学生、一个强教师与冻结自foil开始，等tokens和等时间两种预算分别对比OPD、硬标签fork、软标签fork、随机位置pair。锁定验证选λ与测试检查点，记录低概率强教师token恢复、分数、截断、重复、总教师/foil前向与端到端时间。若收益只因更多算力或测试挑checkpoint，不扩大。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
