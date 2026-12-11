---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2601.01471"
module_id: "module:ContinuousTreatmentAIV:mechanism"
local_validation: "未运行"
---

# ContinuousTreatmentAIV：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/ContinuousTreatmentAIV/精读|Double Machine Learning of Continuous Treatment Effects with Additive Instrumental Variables]]（v4）。在附加工具变量结构下局部识别连续剂量响应，并显式检验权重是否稳定。

## 输入、输出与采用边界

- 输入：连续处理、结果、观察协变量及合格工具变量。
- 输出：局部剂量响应与权重有效性诊断。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：连续补贴/等待动作的因果识别方法储备。

## 计算与训练机制

以工具变量变换π(Z,L)构造结果与工具的条件矩比值μ；加性工具变量条件使其对L平均等于ADRF。用局部统一regular weighting覆盖动作区间，交叉拟合AIPW伪结果后核回归/ERM；加入AIV证伪及权重有效性检验。

采用边界：需要可信工具的独立性/排除限制及特殊加性结构；不是任意业务字段可作工具。权重弱相关与正性不足会不稳定，局部可识别不等于整个动作范围。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

定理3.1给出AIV不成立时的协方差偏差项；模拟表G.1在n=10000区间IV-AIPW RMSE0.0701，忽略未测混杂AIPW0.1782；另一区间非IV模型方差更小，非处处最优。

定位：§2假设、§3–5及附录G表。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先写清候选工具的业务生成机制并做可检验限制与局部强度诊断；模拟已知真值比较DR与IV-DR，在工具不可辩护时仅保留方法储备。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/chensy123-sys/Continuous_treatment_IV)：README列cross_fitting.R；仅静态入口核验，未执行。。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/ContinuousTreatmentAIV-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/ContinuousTreatmentAIV/精读|完整精读与原文]]
