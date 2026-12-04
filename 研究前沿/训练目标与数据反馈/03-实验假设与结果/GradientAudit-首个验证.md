---
type: "实验假设"
status: "待设计"
created: 2026-12-02
paper_id: "arxiv:2611.22449"
experiment_id: "experiment:label-audit-fixed-checkpoint"
local_validation: "未运行"
---

# GradientAudit：首个验证

来源方法：[[研究前沿/训练目标与数据反馈/02-可复用方法卡/GradientAudit-机制与接入]]。原文：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/GradientAudit/精读]]。

## 假设与对照

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/GradientAudit/精读|完整精读]]

`experiment:label-audit-fixed-checkpoint`。固定数据时间、标签成熟窗口、模型checkpoint和审计样本，构造经授权的人工核验子集或可控错标；分别模拟随机、类别相关与难例噪声。对比loss、feature margin、gradient norm、分配margin、label-swap；CL作为额外训练成本对照，若有早期checkpoint单列。

主指标标疑精度、召回、每组误删率、噪声率读数偏差；约束稀有类覆盖、成熟标签不泄漏、CPU/GPU内存和耗时。先只评审计，再按同删除预算固定配方做清洗对照与随机删除对照，报告NLL/Brier/AUC和最差组。预算先单checkpoint和小审计样本，样本数待确认；不外发统计，不执行删除。失败条件是难例/少数类集中误报、无优于同成本最终模型基线，或重训收益不超过随机删除；任何下界用途还必须独立验证$R\le P$。

## 执行条件

- 目标模型或策略：训练数据质量审计与复标优先级；先区分记录错误与随机真实结局
- 最小改动、基线与失败判据：固定最终checkpoint和成熟标签，以独立复核子集比较loss、feature margin、gradient norm、allocation和label-swap，检查precision/recall及少数类误报；再以等删除预算重训并比随机删除。若主要误删真实难例、无同成本收益或R>P，不支持清洗或噪声率下界用途。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
