---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2603.04478"
module_id: "module:MultiTeacherPretraining:mechanism"
local_validation: "未运行"
---

# MultiTeacherPretraining：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/MultiTeacherPretraining/精读|Standing on the Shoulders of Giants: Rethinking EEG Foundation Model Pretraining via Multi-Teacher Distillation]]（v2）。先融合互补教师表示，再把融合目标蒸馏到领域学生。

## 输入、输出与采用边界

- 输入：无标注领域数据、冻结多教师。
- 输出：融合教师目标及领域学生。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：推荐/序列模型预训练中的互补教师融合储备。

## 计算与训练机制

冻结视觉及时序教师，将EEG映射为简单图像和逐通道序列；门控通过masked latent denoising学习融合，再将融合表示蒸馏给Transformer或Mamba学生。

采用边界：教师带大量外部预训练数据，25%目标数据不是总数据成本减少证明；不能直接把推荐序列当图像而假定收益。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【消融】表3 BCI2020-3双教师直接42.80、两阶段59.87、再加音频教师62.00；PhysioNetMI62.56→62.74，增益随任务不同。表2三seed，并非所有指标改善。

定位：§3–5、表2–3。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先冻结候选教师做独立时间窗线性探测，确认互补后比较单教师、均值融合、直接门控和两阶段门控；匹配学生训练预算，计入教师成本。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；正文引用其他项目不等于作者已开源。未执行作者代码。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/MultiTeacherPretraining-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MultiTeacherPretraining/精读|完整精读与原文]]
