---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.10452"
module_id: "module:StructuralBiasGauge:mechanism"
local_validation: "未运行"
---

# StructuralBiasGauge：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/StructuralBiasGauge/精读|The Structural Bias of $\ell_2$-Regularized Cross-Entropy Heads in Class-Incremental Learning: Characterization, Limits, and a Gauge-Anchoring Fix]]（v1）。分任务训练的线性分类头存在坐标锚定偏差；理论修正有明确条件，部分原始实验数字已被作者撤回，按负面边界保存。

## 输入、输出与采用边界

- 输入：冻结特征、任务标签、各类均值与协方差、已训练线性头。
- 输出：跨任务偏差诊断与尺度匹配后的头。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：为跨时段、跨场景独立训练的排序或多任务头提供可比性诊断储备。

## 计算与训练机制

冻结特征、共享协方差高斯类分布下，任务内 softmax 对共同平移不变，L2 正则选择各任务零和 gauge。任务均值不同会产生跨任务判别偏移。理论去中心修正为 w_r 加上 Sigma^{-1} mu_bar_task，偏置减去任务内 mu_r^T Sigma^{-1} mu_r 的均值的一半；有限样本头还需要与实际头尺度匹配，不能直接套人口极限修正。

采用边界：冻结特征、共享协方差、均匀先验、任务标签分离等强假设；DomainNet 本身违反标签分离。本文存在作者明确撤回的实验区间，当前仅作为理论诊断与失败边界储备，不按总体增益推荐。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

理论：给出跨任务偏差与不可忽略错误的构造。修正后的实证：CIFAR-100 中 FIX 低于 WT，原先 82–94% 差距恢复区间撤回。DomainNet DINOv2 WT/FIX/J 为 50.6/53.1/68.3，CLIP 为 53.8/62.9/71.5；尺度匹配仅在部分骨干有效，另两种过度修正。表中仍保留部分旧数值，不能作有效效果证据。

定位：§3–5 理论定义；§6 Post-hoc de-centering benchmark 及 provenance 说明。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先在冻结表示与固定自然分布验证集上比较原头、仅截距校准、尺度匹配修正；记录各任务校准和总体 AUC。修正比简单校准差或稀有任务退化则失败。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/miladkhademinori/structural-bias)：已回读标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/StructuralBiasGauge-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/StructuralBiasGauge/精读|完整精读与原文]]
