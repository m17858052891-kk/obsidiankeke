---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2608.03200"
module_id: "module:EntropyBalancedFunctionalPS:mechanism"
local_validation: "未运行"
---

# EntropyBalancedFunctionalPS：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/EntropyBalancedFunctionalPS/精读|Causal effects of midlife body mass index trajectories on metabolic health: a propensity score weighting framework for functional exposures, confounders and outcomes]]（v2）。在函数型处理的有限主成分空间直接做熵平衡，再估计作用曲线。

## 输入、输出与采用边界

- 输入：处理轨迹、处理前混杂及结果。
- 输出：平衡权重和效应曲线。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：等待/动作强度轨迹的效应建模储备。

## 计算与训练机制

FPCA压缩处理及函数混杂；对保留分量、混杂及乘积矩约束做熵平衡，求权重后用加权函数型边际结构模型估计效应。

采用边界：需无未测混杂、重叠和有限表示充分；不自动解决受过去处理影响的时变混杂。权重耗时不含FPCA。医学应用非本文业务效果。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【仿真】表1 n500/200重复，Setting1 MISE .0540，对未加权.2722、FSW.0917；表2提升结果回归截断后MISE升至.3552，偏差降低不保证方差受控。

定位：§2–3、表1–3、§5。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先用已知真值轨迹仿真比较标量汇总和FPCA熵平衡，扫描保留维度并报ESS、平衡、偏差方差；重叠不足或时变混杂未解决时不解释为因果。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/NicoleFontana/FPScausal)：本次访问HTTP 404，未取得有效仓库。。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/EntropyBalancedFunctionalPS-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/EntropyBalancedFunctionalPS/精读|完整精读与原文]]
