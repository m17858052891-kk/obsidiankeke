---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2607.29295"
module_id: "module:BayesianFusionSurvival:mechanism"
local_validation: "未运行"
---

# BayesianFusionSurvival：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/BayesianFusionSurvival/精读|Bayesian fusion forests for heterogeneous treatment effects on right- and interval-censored survival from randomized and real-world data]]（v2）。将RCT与观察性生存数据分解为共享预后、来源偏差、效果和混杂项。

## 输入、输出与采用边界

- 输入：随机/观察来源、动作、区间或右删失时间。
- 输出：个体异质log时间效果与后验不确定性。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：履约/取消时间的RCT—OBS融合储备。

## 计算与训练机制

对log时间建立AFT分解，各部分用贝叶斯树集成；来源特有混杂函数吸收RWD偏差，处理效果跨来源共享。层级Dirichlet过程混合刻画来源误差，潜在时间按右删失/区间删失区间采样，后验可投影成简单树解释。

采用边界：核心换取条件是效果跨源可迁移、重叠与适当删失机制；时间不变加速因子不支持任意延迟/衰减效应。后验区间尚无频率学保证。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

模拟RCT150+RWD350；附录表给出融合RMSE0.719、95%覆盖0.956，优于所列单源/简单合并对照。真实应用有更多正效应后验，但不能据此验证无偏。

定位：§2–3、Web Table1与§5局限。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：构造删失及跨源效应漂移半合成对照，固定树类比较RCT-only、直接合并、融合；检验偏差、覆盖率与违背可迁移时退化，再考虑业务数据。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://cran.r-project.org/package=FusionForests)：CRAN FusionForests 1.1.3可见，含RCT/OBS融合及生存功能；未安装或复现。。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/BayesianFusionSurvival-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/BayesianFusionSurvival/精读|完整精读与原文]]
