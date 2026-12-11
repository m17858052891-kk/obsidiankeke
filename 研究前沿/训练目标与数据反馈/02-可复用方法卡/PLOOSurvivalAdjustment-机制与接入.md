---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.09270"
module_id: "module:PLOOSurvivalAdjustment:mechanism"
local_validation: "未运行"
---

# PLOOSurvivalAdjustment：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/PLOOSurvivalAdjustment/精读|Bias-reduced covariate adjustment for survival outcomes in randomized controlled trials with leave-one-out]]（v1）。保留全体协变量信息、只留出自身结果和处理的部分LOO校正，减少生存A/B回归调整的自身观测偏差。

## 输入、输出与采用边界

- 输入：RCT生存/删失数据、预先指定基线协变量。
- 输出：偏差减小的调整统计量及区间。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：储备给等待/取消时长A/B分析和高维协变量降方差。

## 计算与训练机制

将log-rank贡献O_i线性调整；估第i个样本的β^-i时保留全样本协方差Σ̂，只在X_l O_l和处理权重项去掉i。把(π−A_i)X_iᵀ(β_1^-i+β_0^-i)加回未调整统计量，并用包含线性及成对二次部分的专门方差估计；不只替换标准误。

采用边界：RCT/非信息删失与正则条件；不是任意p≥n下保证。HR依赖工作模型，不等于业务均值效果；不能把更多拒绝率当作更好方法。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

表1 n=100,p=25、均分随机试验：普通OLS调整的95%HR覆盖76.47%，PLOO95.08%；表2不均分覆盖55.17%与94.74%。论文同时保留无效方差/极端区间排除口径，不能忽略失败拟合而只比较功效。

定位：§3.1式(4)–(5)、§3.2方差、表1–2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：用固定随机化设计的零效应/已知效应回放比较未调整、OLS、LOO与PLOO；主要验收错误率、覆盖，次看功效和区间长度，计入失败拟合。若零效应错误率升高则否决。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/zhuan123093/Survival-time_to_event)：仓库跳转后可见INDEX.csv、MANIFEST.csv、methods.R、loo.R；未运行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/PLOOSurvivalAdjustment-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PLOOSurvivalAdjustment/精读|完整精读与原文]]
