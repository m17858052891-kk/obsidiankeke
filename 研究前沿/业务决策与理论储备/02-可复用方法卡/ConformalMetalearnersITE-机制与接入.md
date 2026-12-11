---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2308.14895"
module_id: "module:ConformalMetalearnersITE:mechanism"
local_validation: "未运行"
---

# ConformalMetalearnersITE：机制与接入

来源：[[研究前沿/业务决策与理论储备/01-论文原文与精读/ConformalMetalearnersITE/精读|Conformal Meta-learners for Predictive Inference of Individual Treatment Effects]]（v2）。用DR/IPW伪结果校准个体效果区间；新版明确旧保证的漏洞并给出更宽的上尾均值校准。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：升舱/干预效果不确定性与伪结果评估的边界储备。

## 计算与训练机制

分nuisance拟合、CATE训练、校准三份数据，V=abs(tauhat−pseudoY)。已知倾向分时DR/IPW分数对真实ITE残差具单调凸序；普通分位数需额外尾部交叉条件，只有alpha低于未知alpha星才保证。新版用Qplus=Q+sum(max(V−Q,0))/(alpha*n)替换分位数，在连续有限均值分数下给渐近覆盖。

采用边界：目标是随机ITE的边际预测覆盖，不是CATE置信区间或逐用户条件保证。已知倾向分及无混杂/一致性/正性仍必要；普通分位数不能宣称固定90/95%分布无关，superquantile为渐近且更宽。v1理论和实验不能沿用。

## 效果证据和最小采用

【修订/反例】即使nuisance和CATE完全正确，Bernoulli反例p=.15可在90%目标时仅85%覆盖。【重跑实证】更正RMSE广播、X伪结果、IHDP缩放、NLSM特征后，DR区间在多数设定较短，但点估计不普遍优于WCP。

定位：§2.1、§3、§4、§5.2、附录A.5、Errata。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先在已知潜在结果模拟中复现新版反例，比较普通分位数、上尾均值和WCP的覆盖/宽度；真实RCT只有事实结果，不能直接检验单人的ITE覆盖，不用区间宽度替代策略收益验证。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/AlaaLab/conformal-metalearners；https://github.com/lihualei71/cfcausal。未在本地运行。

[[研究前沿/业务决策与理论储备/03-实验假设与结果/ConformalMetalearnersITE-首个验证|实验假设与失败判据]] · [[研究前沿/业务决策与理论储备/01-论文原文与精读/ConformalMetalearnersITE/精读|完整精读与原文]]
