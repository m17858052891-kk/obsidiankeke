---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.04306"
module_id: "module:BenefitProbabilityBounds:mechanism"
local_validation: "未运行"
---

# BenefitProbabilityBounds：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/BenefitProbabilityBounds/精读|Targeted/Double Machine Learning for Bounds on the Conditional Probability of Benefit]]（v1）。用RCT识别反事实边际，用OBS补事实联合分布，再估计个体获益/受损概率的界。

## 输入、输出与采用边界

- 输入：RCT与OBS的统一二元动作、结果、协变量和来源指示。
- 输出：获益/受损概率上下界。
- 耦合依赖：一致性、RCT随机化、联合潜在结果可迁移、来源与动作重叠。OBS允许存在未测混杂。
- 接入位置：升舱或换车动作的收益与伤害风险分解，前提是动作与最终结果有共同定义。

## 计算与训练机制

交叉拟合m=P(Y(s)=y)、q=P(Y=y,T=s|OBS)、e，再对DR伪结果回归。把q投影到与m/e相容区间，构造rho：事实组q、反事实组m-q；下界=sum max(0,rho00+rho11-e)，上界=sum min(rho00,rho11)。另一策略对max/min平滑后做一次正交校正，存在平滑偏差。

采用边界：RCT是随机分配、OBS是基线用药，两者一致性/可迁移性可能失败。更窄估计界不证明更准，也未计入全部估计不确定性；等权决策仍由CATE确定。

## 效果证据和最小采用

【理论与100次仿真】n=5k/10k/20k，直接plug-in比平滑估计下界iMSE低34%–55%、上界低38%–42%；模型错设时次序可变。【WHI观察】平均界宽5.6pp，trial-only6.6pp；不是置信区间也不是临床验证。

定位：§2识别假设、§3算法1–2、§4表1、§5表3、§6局限。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先用可控混杂/重叠的合成数据比较trial-only、plug-in、平滑界，评估覆盖真实识别界及界宽；再检验跨来源定义和支持集。未确认字段待确认，未运行。

代码入口核验：尚未核实可复用官方代码入口。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/BenefitProbabilityBounds-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/BenefitProbabilityBounds/精读|完整精读与原文]]
