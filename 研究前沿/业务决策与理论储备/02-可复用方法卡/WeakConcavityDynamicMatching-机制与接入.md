---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2506.09924"
module_id: "module:WeakConcavityDynamicMatching:mechanism"
local_validation: "未运行"
---

# WeakConcavityDynamicMatching：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/WeakConcavityDynamicMatching/精读|On the Linear Programming Model for Dynamic Stochastic Matching and Its Application to Pricing]]（v4）。研究含耐心的动态匹配成本曲率，用流体LP及MM求价格。

## 输入、输出与采用边界

- 输入：到达率价格曲线、耐心和匹配成本。
- 输出：价格及流体成本近似。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：匹配等待与价格联动理论储备。

## 计算与训练机制

Poisson到达、指数耐心、价格与到达率一一对应；成本LP近似CTMDP。正未匹配率/非退化最优基关联弱凹性。每步解LP取原对偶，以弱凹修正ρ构造利润下界，最大化后检查真实目标，失败增ρ；不需要保存策略混合。

采用边界：利润一般非凹，收敛一阶点非全局最优；弱凹/LP精确需明确耐心与成本条件；异质耐心不自动沿用同质结论；主模型未匹配仍服务，不直接等于取消。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

N=100、成本.7、耐心率1/5案例MM1.6秒4.3次迭代，对PG100步9.8秒30.3次，目标均64.89；真实Chicago数据参数化案例，非线上实验。

定位：§2模型、§3条件、算法1、表2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同到达/耐心模型，比较LP-MM、调参PG与小规模精确MDP；测利润gap、未匹配及运行时间，若非指数耐心下失真则不作线上依据。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/chen-jl99/pricing-dynamic-matching)：已回读仓库标题与README确认论文对应及入口；未逐文件核验、未执行。。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/WeakConcavityDynamicMatching-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/WeakConcavityDynamicMatching/精读|完整精读与原文]]
