---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2603.22900"
local_validation: "未运行"
---

# CensoringOPE：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/CensoringOPE/精读|Off-Policy Evaluation and Learning for Survival Outcomes Under Censoring]]（v2）。在策略概率比之外加入删失生存概率权重，以IPCW-DR评估时间相关策略价值。

## 输入、输出与采用边界

- 输入：见机制正文。
- 输出：见机制正文。
- 耦合依赖：需逐项核实数据与实现依赖。
- 接入位置：潜在迁移方向见下文；具体接入模型待确认。

## 计算与训练机制

接口：动作日志+事件/观察终止时间+倾向概率 → G/Ŝ 估计 → IPCW-DR 策略价值/RMST → 候选策略比较。对仍在等待终局反馈的任务，其价值首先是厘清“未观测”与“负例”；不是直接把所有迟到转化都视为同一删失机制。

业务可以研究“多长时间内完成/响应”的动作条件生存价值，是否最大化存活还是最小化等待时间需先固定事件含义。该框架也容纳只在转化时付成本的预算定义，但不能替代实际补贴口径核对。本文源码已在 [arXiv v2 ancillary files](https://arxiv.org/src/2603.22900v2/anc) 公开，已核 README、estimators/learners、模拟与 Starbucks pipeline 文件入口；未运行。

## 效果证据和最小采用

v2半合成Starbucks Table1 IPCW-DR MSE10.7，对DR190.1；Table2预算约束可行率0.95，并非线上A/B。

定位：精确v2 §2假设；§3Eq4–5/Theorem3.1；§5Tables1–2；AppendixC.5。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在已成熟且倾向可识别日志中可控提前截断，固定候选策略，对比完整真值、DR、IPCW-IPS/DR；看价值/RMST偏差方差与权重尾部。扰动删失模型若偏差反弹，不能以DR名义宣称稳健。

代码入口核验：arXiv v2 ancillary公开README、估计器、学习器、模拟与Starbucks脚本；未运行。。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/CensoringOPE-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/CensoringOPE/精读|完整精读与原文]]
