---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2610.19643"
module_id: "module:EffectiveHazardDimension:mechanism"
local_validation: "未运行"
---

# EffectiveHazardDimension：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/EffectiveHazardDimension/精读|Effective Dimension of Hazard Features in Survival Regression: Rank, Model-Imposed Relations and Inference]]（v2）。审计生存模型输出的风险峰值、分位数等是否被模型结构绑定，按有效秩做联合推断。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：取消/接驾风险曲线的可表达性审计和阈值解释储备。

## 计算与训练机制

对log hazard参数导数求局部切空间秩；除去常数level方向得到temporal rank。固定模型输出G的Jacobian决定functional rank及模型恒等关系；秩正则时用协方差广义逆和结构秩自由度做Wald，零假设秩下降时需已知秩截断或状态坐标检验。

采用边界：只针对局部参数工作模型；数值秩本身不能保证卡方近似。模型错设时推断是伪真参数而非真实风险曲线；峰形边界k接近1时近似不均匀，不适用于直接无限维非参数估计。

## 效果证据和最小采用

【理论/仿真】PH强制共同峰时，AFT强制峰时×峰高恒定，Weibull AFT甚至仅改变level。3000次仿真用正确结构秩拒绝率.045–.053，用输出数量作自由度≤.021；组间普通检验可膨胀到.091–.099。

定位：§2.1/2.4、§4.2/4.4、§5.2、§7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在拟合前列出希望独立变化的峰时、峰高和累计风险，检查PH/AFT是否强制关系；以时间留出比较更灵活模型的校准和风险曲线，并用结构秩或bootstrap检验，禁止把恒等式当数据发现。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/EffectiveHazardDimension-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/EffectiveHazardDimension/精读|完整精读与原文]]
