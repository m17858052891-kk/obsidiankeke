---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.04473"
module_id: "module:EpICL:mechanism"
local_validation: "未运行"
---

# EpICL：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/EpICL/精读|EpICL: Epistemic Tabular Foundation Models for Full Bayesian Inference]]（v1）。用上下文条件Student-t过程输出多条预测之间的联合不确定性，而非仅独立边际。

## 输入、输出与采用边界

- 输入：表格上下文与标签、无标签query和context副本。
- 输出：联合预测分布、函数与噪声不确定性。
- 耦合依赖：连续回归为主，GP精确条件化O(n³)；学到的过程不是任意真实分布的精确贝叶斯后验。
- 接入位置：履约预估汇总、预算方案总收益风险和小样本模型不确定性。

## 计算与训练机制

head输出m、noise、amplitude及32维kernel特征；k=vv' exp(-||u-u'||²/2)，对context标签作闭式均值/协方差更新。逆Gamma公共尺度产生Student-t，单调spline warp加Jacobian，优化joint NLL。可用copula quantile映射接其他模型边际，保留联合秩依赖。

采用边界：核/warp/noise本身在非latent版视为已知；近似随机特征在远处低估认知不确定性。联合依赖对大iid上下文可能很小；分类head未完成。

## 效果证据和最小采用

【240合成/半合成因果数据】T-learner ATE95%区间覆盖.95±.03，相对CNP宽度几何均值.48；S-learner更窄.35但覆盖.91±.04。CausalPFN校温后若独立汇总覆盖仅.54±.06。不是真实业务RCT效果或一般因果识别保证。

定位：§2.1/2.3、§4.2.2、附录表I.4、§6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同一边际模型比较独立采样、经验相关/cluster bootstrap与copula联合，按相关订单组评估覆盖、宽度和决策regret；先检查原因果识别假设，预算待确认，未运行。

代码入口核验：原文官方入口待静态核验，未执行。 原文代码线索：https://github.com/ElSacho/EpICL。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/EpICL-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/EpICL/精读|完整精读与原文]]
