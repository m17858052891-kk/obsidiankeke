---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2609.26977"
module_id: "module:TieHandlingAudit:mechanism"
local_validation: "未运行"
---

# TieHandlingAudit：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/TieHandlingAudit/精读|Tie Handling Is Part of the Evaluation Protocol: An Order-Invariance Audit for Tie-Heavy Recommender Scores]]（v2）。并列分数的排序规则会机械改变离线指标，必须把输入顺序从评估结果中剥离。

## 输入、输出与采用边界

- 输入：固定候选身份、标签和分数。
- 输出：顺序不变的rank及并列期望指标。
- 耦合依赖：精确并列定义和重复候选规则须固定；论文主公式适用于每行一个正例。
- 接入位置：模型自进化的选模评估、规则/量化候选排序。

## 计算与训练机制

若a个分数更高、并列块t个，随机并列下Hit@k=max(0,min(t,k-a))/t，NDCG为块内合法rank折扣平均。用稳定ID hash次关键字实现确定性排序，另报精确期望与多hash波动。只改变并列规则，不重采负例或模型分数。

采用边界：离线评估机制反例，不是新模型胜出；Amazon负例未保证唯一，full-catalog未实证。连续精排并列少时影响可能很小。

## 效果证据和最小采用

【固定分数审计】Amazon30000行1正30负，NDCG10输入顺序.8474→hash.1702，解析期望.1693、100hash均值.1694±.0012；无并列残差分数.1689→.1685。MovieLens10000用户同机制，但行级原始结果未保留。

定位：§3式1–2、§4协议、表2–3、§7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：对当前冻结预测数组做候选顺序置换，保持身份/标签/分数不变；比较原实现、ID-hash与并列期望，统计跨top-k边界的并列比例。任何指标变化超数值误差即查实现，未运行，数据预算待确认。

代码入口核验：原文代码入口尚未逐文件核验。 原文代码线索：https://github.com/Guoo123/tie-evaluation-audit。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/TieHandlingAudit-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TieHandlingAudit/精读|完整精读与原文]]
