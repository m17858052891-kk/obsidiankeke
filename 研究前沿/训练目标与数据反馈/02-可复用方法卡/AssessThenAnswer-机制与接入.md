---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2612.07023"
module_id: "module:AssessThenAnswer:mechanism"
local_validation: "未运行"
---

# AssessThenAnswer：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/AssessThenAnswer/精读|Assess, Then Answer: Limiting Over-Refusal in Multilingual Safety Self-Distillation]]（v1）。把特权上下文下的风险评估与教师回答分开，再在学生自己的轨迹上蒸馏。

## 输入、输出与采用边界

- 输入：训练期特权上下文与学生轨迹。
- 输出：部署期无特权输入的学生模型。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：特权信息蒸馏及多目标错误权衡；潜在迁移，业务落点待确认。

## 计算与训练机制

冻结同一backbone分别充当assessor与teacher；assessor看英语及目标语请求，生成decision/reason/avoid/allow/language结构化引导；teacher可修正决定并给学生轨迹token分布，学生用无权重reverse-KL学习，推理无需特权上下文。

采用边界：与MSD比较还改变损失加权，不能全归因两阶段教师；每配方单seed，自动语言/安全裁判可能偏差。非履约概率建模结果。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【整体】表1 Qwen3.5 ORR从MSD17.2降到ATA10.4，ASR1.0→1.1；【消融】表3 Ministral decision-only ASR5.6/ORR4.6，full guidance2.9/6.7，存在取舍。

定位：§3–5、表1/3、Limitations。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定教师/学生、样本与步数，对照单阶段、只决策、完整引导，另单独开关权重；以两类错误和原功能回归共同评估，若仅牺牲一种错误换另一种则不宣称全面改善。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；正文引用其他项目不等于作者已开源。未执行作者代码。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/AssessThenAnswer-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AssessThenAnswer/精读|完整精读与原文]]
