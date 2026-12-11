---
type: "实验假设"
status: "待设计"
created: 2026-12-07
paper_id: "arxiv:2612.04978"
experiment_id: "experiment:VerifiedKernelMemoryScaling:first-validation"
local_validation: "未运行"
---

# VerifiedKernelMemoryScaling：首个验证

来源方法：[[研究前沿/模型自进化/02-可复用方法卡/VerifiedKernelMemoryScaling-机制与接入]]。原文：[[研究前沿/模型自进化/01-论文原文与精读/VerifiedKernelMemoryScaling/精读]]。

## 假设与对照

**假设。** 自动研究的案例库怎样挑示例，且不靠更长上下文掩盖成本？

**最小对照。** 固定任务、验收、token与调用预算，比较随机/语义相似/specLift案例，计入建库+prefill+验证，留出不同任务族；若只对四类复用成立则储备不扩推。预算待确认，未运行。

该设计为迁移假设，论文数值不计作本地实验结果。

## 执行条件

- 目标模型或策略：AutoResearch案例检索、冻结评估器及实验验收机制。
- 最小改动、基线与失败判据：固定任务、验收、token与调用预算，比较随机/语义相似/specLift案例，计入建库+prefill+验证，留出不同任务族；若只对四类复用成立则储备不扩推。预算待确认，未运行。
- 数据与评价协议按上文具体首验；未落实的样本量、分组和执行来源待确认。
- 预算：重复次数、种子、算力、运行时长与费用上限待确认；涉及服务时另定SLA，先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
