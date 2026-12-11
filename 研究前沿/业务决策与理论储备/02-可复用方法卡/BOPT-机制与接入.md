---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.04553"
module_id: "module:BOPT:mechanism"
local_validation: "未运行"
---

# BOPT：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/BOPT/精读|Bayesian Imputation for Conditional Average Treatment Effect Estimation with Missing Binary Treatments]]（v1）。在因果识别与缺失机制假设下联合建模缺失动作、结果、特征及CATE不确定性。

## 输入、输出与采用边界

- 输入：观测协变量、二元动作、连续结果和各缺失标记。
- 输出：后验CATE与多重填补数据。
- 耦合依赖：SUTVA、无未测混杂、positivity；缺失机制MAR或明确ICIN限制，不是任意MNAR可识别。
- 接入位置：uplift动作日志缺失的理论/统计储备。

## 计算与训练机制

联合似然分为BART outcome、probit propensity、covariate model及missingness。Gibbs轮替参数与缺失量；由联合分解，缺失动作采样需兼顾结果似然和propensity而非仅后者。ICIN每个缺失指示可依赖其他变量但不依赖自身未观测值。

采用边界：MCMC多峰与工作模型错误影响结论；可疑日志缺失应优先修数据；预测补动作不代表已识别真实干预。

## 效果证据和最小采用

【1000模拟】仅缺动作BOPT MSE2.54/coverage95.1%，OMIT2.80/96.0%，配对差CI .11–.41；少数链卡在零效应模式。【500模拟】加缺结果/特征覆盖仅88.2%–90.1%，低于名义95%。

定位：§2.1、§3联合似然/缺失机制、表1–2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：已知完整仿真或历史完整子集人为遮蔽动作，比较完整oracle、删除、MICE、联合填补；测CATE误差/区间覆盖并做MNAR敏感性、多链诊断。预算待确认，未运行。

代码入口核验：原文官方入口待静态核验，未执行。 原文代码线索：https://github.com/joshlim789/bopt。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/BOPT-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/BOPT/精读|完整精读与原文]]
