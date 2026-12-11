---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2605.11694"
module_id: "module:AugmentedLagrangianCMDP:mechanism"
local_validation: "未运行"
---

# AugmentedLagrangianCMDP：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/AugmentedLagrangianCMDP/精读|Augmented Lagrangian Method for Last-Iterate Convergence for Constrained MDPs]]（v2）。用增广拉格朗日控制约束，理论保证聚焦最终策略而非历史混合。

## 输入、输出与采用边界

- 输入：折扣MDP、奖励和约束阈值。
- 输出：单个最终随机策略。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：带预算/体验约束的等待匹配策略储备。

## 计算与训练机制

AL对约束余量Vci−bi−λi/β的负部加二次惩罚；外层更新乘子，内层把约束组合成策略依赖伪奖励并用PQA求给定精度。表格与loglinear分开分析，神经策略以PPO类内求解验证。

采用边界：全局最终策略结论需探索、可行性、函数逼近误差条件；非线性实验证据不继承表格定理；不能把均值安全当逐次安全。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

理论总PG调用表格O(ε^-6)，外层O(ε^-2)依赖每步oracle精度，不能混称全部复杂度。表2 PPO-ALM Ant CV2.40±5.45仍可能违规，SPMA-ALM −2.68±5.69；非全面优于PPO-Lag。

定位：§3式2、§4/5 oracle、表1及附录表2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定模拟环境和总交互，比普通Lagrangian与AL最后策略，同时测均值/尾部违规与回报；内层精度/成本不可承担或最后仍违规则不部署。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/sudo-michael/augmented-lagrangian-method-cmdp)：已回读仓库标题与README确认论文对应及入口；未逐文件核验、未执行。。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/AugmentedLagrangianCMDP-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/AugmentedLagrangianCMDP/精读|完整精读与原文]]
