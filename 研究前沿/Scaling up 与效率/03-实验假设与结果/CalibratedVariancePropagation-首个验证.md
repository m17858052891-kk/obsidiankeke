---
type: "实验假设"
status: "待设计"
created: 2026-12-09
paper_id: "arxiv:2606.16214"
experiment_id: "experiment:CalibratedVariancePropagation:first-validation"
local_validation: "未运行"
---

# CalibratedVariancePropagation：首个验证

来源方法：[[研究前沿/Scaling up 与效率/02-可复用方法卡/CalibratedVariancePropagation-机制与接入]]。原文：[[研究前沿/Scaling up 与效率/01-论文原文与精读/CalibratedVariancePropagation/精读]]。

## 假设与对照

**假设。** 不确定性推理能否避免几十次完整前向？

**最小对照。** 固定后验、校准样本及目标硬件，比MC、温度缩放和CVP，检验独立时间段NLL/风险覆盖曲线和端到端延迟；只拟合MC而不改善决策拒绝质量则不采用。 数据与预算待确认；本地未运行。

该设计为迁移假设，论文数值不计作本地实验结果。

## 执行条件

- 目标模型或策略：履约概率不确定性和低成本置信估计储备。
- 最小改动、基线与失败判据：固定后验、校准样本及目标硬件，比MC、温度缩放和CVP，检验独立时间段NLL/风险覆盖曲线和端到端延迟；只拟合MC而不改善决策拒绝质量则不采用。 数据与预算待确认；本地未运行。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
