---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2502.07295"
module_id: "module:CanonicalTargeting:mechanism"
local_validation: "未运行"
---

# CanonicalTargeting：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/CanonicalTargeting/精读|Targeted Regularization for Causal Effects on the Canonical Scale]]（v3）。校正目标必须与最终估计尺度一致，同时检验有限样本方差。

## 输入、输出与采用边界

- 输入：明确目标尺度、结果与倾向估计。
- 输出：目标匹配的正则校正及边界。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：目标函数与因果评估尺度一致性；只有确需canonical目标时考虑，不替代普通履约率。

## 计算与训练机制

目标E[h(μ)]的扰动需q=h′(m)/p，在canonical尺度θ=h(m)+qε更新，反链得均值κ′(θ)；NLL加canonical targeting损失。固定 nuisance 下均值校正留下Cov(h′(μ),δ)+O(ur+r²)，对准尺度才有二阶控制。

采用边界：E[logit μ]≠logit Eμ也≠概率ATE；局部overlap/紧区间及优化误差条件不可省。h′在极端概率放大误差，理论二阶不等于有限样本更好。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【理论与负结果】§3命题3.3给局部偏差；同数据初始化骨干E1四个A4−A3风险区间全含0，连续Bernoulli bias小但variance升，整体风险甚至较mean TR高。没有一般联合训练风险优势。

定位：§3.2式6–9、§4.1式10–12、§5.2表1、§6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：已知真值半合成数据固定nuisance先验，对比不校正、均值/正确尺度校正并分解bias²和variance；若总MSE/覆盖不改善则保留理论价值不接入。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；正文引用其他项目不等于作者已开源。未执行作者代码。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/CanonicalTargeting-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CanonicalTargeting/精读|完整精读与原文]]
