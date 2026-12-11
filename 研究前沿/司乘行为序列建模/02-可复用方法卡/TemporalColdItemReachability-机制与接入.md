---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2607.21101"
module_id: "module:TemporalColdItemReachability:mechanism"
local_validation: "未运行"
---

# TemporalColdItemReachability：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/TemporalColdItemReachability/精读|Can Generative Recommendation Reach Cold Items? A Temporal Perspective on Semantic-ID Generation]]（v2）。以时间切分、token支持分层和oracle前缀定位生成式召回的冷启动边界。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：新司机/新选项候选的生成召回评估及序列模型选型。

## 计算与训练机制

全局时间切分后把目标分为已见/新item，再区分全token已见、至少一token未见和不同长度prefix已见；逐层强制正确prefix诊断尾部解码，另将候选打分聚合到同语义桶比较。

采用边界：oracle只用于诊断不可部署；主要是TIGER式SID/既定tokenizer，不能泛化所有生成推荐。精确SID命中和业务多候选Recall不同，候选scorer扩覆盖可能牺牲已见项。

## 效果证据和最小采用

【诊断】Sports40.5%冷item全token已见，R@20仅.00006；WeiboDaily冷item全部token已见，R@20 .00092。强制前两token后冷SID精确率.01493，已见.75122。

定位：§3、§4.2/4.3、§5、§6.2、表2–3。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在打分时可见的候选库做时间回放，按item/token/prefix冷度分层，并保持相同候选预算比较生成和内容scorer；oracle前缀只定位瓶颈，若新候选不可达则保留打分/检索补路。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/Lucas-PJ/GRColdItemReachability。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/TemporalColdItemReachability-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/TemporalColdItemReachability/精读|完整精读与原文]]
