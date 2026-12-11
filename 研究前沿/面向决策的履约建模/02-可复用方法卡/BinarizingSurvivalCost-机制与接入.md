---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2608.04046"
module_id: "module:BinarizingSurvivalCost:mechanism"
local_validation: "未运行"
---

# BinarizingSurvivalCost：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/BinarizingSurvivalCost/精读|The Cost of Binarizing Survival Outcomes in Clinical Prognostic Modeling]]（v2）。把事件时间压成固定窗二分类会改变特征筛选；保留时间与删失的对照有价值。

## 输入、输出与采用边界

- 输入：事件时间、删失指示、协变量。
- 输出：生存感知特征集与风险预测。
- 耦合依赖：Cox比例风险与条件非信息删失需检查；学习图不自动给出因果调整集。
- 接入位置：履约/取消时间建模与固定观察窗标签诊断。

## 计算与训练机制

feature-feature沿离散BN评分，feature-outcome用Cox部分似然/LRT；DAG邻域、stepwiseCox与univariateCindex至少2/3共识选特征，再训练Cox/RSF/GBS。关键实验在相同可二分患者上只换评分以分离增加样本影响。

采用边界：论文G-computation依赖未测混杂/因果图假设，不能仅凭BN叫已识别因果效果。共识选集与纯图Markov blanket不是同一理论对象。

## 效果证据和最小采用

【消融】放疗同2635患者保留8/9生存特征、手术同620保留5/5并多一项；提示目标形式贡献。【局限】手术仅35事件，.726与.648的CI重叠。与生存原生LASSO/RSF未显著胜出；附录称size-matched却表列9对6、5对4，不能视作完全匹配控制。

定位：§3、§5.2表3、§6.4、附录J表12。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同一订单/时间切分，比较固定窗分类、含删失的离散hazard/Cox；同特征数量评估多时间窗校准、Brier及策略相关损失，分离目标形式和样本量。预算待确认，未运行。

代码入口核验：未完成官方代码逐文件核验。 原文代码线索：https://github.com/xinformatics/COBS。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/BinarizingSurvivalCost-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/BinarizingSurvivalCost/精读|完整精读与原文]]
