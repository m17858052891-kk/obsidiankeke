---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.05912"
module_id: "module:PriceOfDecoupling:mechanism"
local_validation: "未运行"
---

# PriceOfDecoupling：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/PriceOfDecoupling/精读|The Price of Decoupling Recommendation and Exploration in Hybrid Policy Identification]]（v1）。联合选择最终推荐策略与补充探索，减少被固定离线策略锁定后的认证成本。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：离线选策略与后续探索联合规划的理论储备。

## 计算与训练机制

有限MDP上以历史各替代模型的带符号证据缺口z构造min t: t*K(omega)+Gamma*v≥z，联合优化策略扰动v与探索占用流omega；全样本Dirichlet混合似然证书配合独立fallback保证PAC。

采用边界：已知奖励/公共支持、pmin>0、covered-face cusp等正则；高置信渐近临界窗n≈log(1/delta)/I，精确认证oracle在高维未解决。几千倍数字来自特制低维例子，不是业务普遍收益。

## 效果证据和最小采用

【理论/构造实验】单残差方向cJoint=m/d*，锁定策略cAF=m/dbal；构造族可放大到Θ(1/I)与Θ(H)。500配对run/点模拟支持分离，但采用pilot-free经验采样和预定caps，非完整理论算法逐字复现。

定位：定理4.1、§5.1、§6、附录J1–J2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先在可审计小型模拟器中固定历史日志与置信目标，比较锁定策略后采样、联合策略/采样和独立从零；检查PAC错误、在线样本与求解耗时；不能将已验证策略安全性外推到未经建模动作。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/PriceOfDecoupling-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/PriceOfDecoupling/精读|完整精读与原文]]
