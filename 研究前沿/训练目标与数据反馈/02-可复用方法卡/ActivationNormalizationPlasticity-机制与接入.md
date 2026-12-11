---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.10707"
module_id: "module:ActivationNormalizationPlasticity:mechanism"
local_validation: "未运行"
---

# ActivationNormalizationPlasticity：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/ActivationNormalizationPlasticity/精读|Activation Functions and Normalization in Deep Continual Learning]]（v1）。激活函数与归一化的组合影响持续可训练性，单独更换激活结论不足。

## 输入、输出与采用边界

- 输入：连续任务、激活/归一化/正则配置。
- 输出：塑性与泛化的匹配对照。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：履约/序列模型长期增量训练的塑性诊断。

## 计算与训练机制

在同ResNet18上交叉26激活与三归一化，比较每任务重置和连续训练；逐组合调学习率/L2，进一步测label smoothing、warmup及归一化仿射参数免L2。用当前任务学习差距与旧知识遗忘区分塑性。

采用边界：阶段逐步加入类别并最终训练全量，与严格无旧数据CL不同；大规模调参本身有成本。单一CNN基准不能直接外推Transformer/推荐。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

CIFAR100 20阶段五seed：LayerNorm+ReLU连续最终约1%而GELU73.21%；BatchNorm下ReLU72.06、GELU75.66。不是任意场景GELU全面优。

定位：§3–4、表1–2、图7及附录配置。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定数据顺序和预算，先检查norm参数正则、warmup和软标签，再小范围激活×归一化对照；同时看新批拟合速度、旧切片和校准，不能把更长训练当配置收益。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；引用基线仓库不等于作者已开源，未执行作者代码。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/ActivationNormalizationPlasticity-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ActivationNormalizationPlasticity/精读|完整精读与原文]]
