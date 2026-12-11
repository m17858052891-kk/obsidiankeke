---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2601.22694"
module_id: "module:TRM-SemanticTokens:mechanism"
local_validation: "未运行"
---

# TRM-SemanticTokens：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/TRM-SemanticTokens/精读|Semantic Tokens Beat IDs in Large Ranking Models: A Scaling Law Perspective]]（v2）。用协同对齐语义token与高频组合记忆token替换独立ID，并加生成辅助目标。

## 输入、输出与采用边界

- 输入：内容表示、query-item正反馈和item共点击。
- 输出：混合token及排序分数。
- 耦合依赖：需稳定语义编码、RQ/BPE词表版本与行为日志；不直接解决数值价格编码。
- 接入位置：多场景排序、候选实体泛化和冷启动表示储备，先评估实体内容是否有稳定语义。

## 计算与训练机制

对比学习对齐内容和协同表示，RQ-Kmeans生成共享gen-token；BPE挖高频token组合为独立mem-token，分开hash到deep/wide分支，wide dropout。BCE排序与正例SID自回归CE联合，context互见、SID因果mask。

采用边界：新旧ID流量与内容可用性决定收益；scaling为有限规模拟合/有条件分析，不能承诺任意放大。线上更换架构和容量混杂。稀疏存储单位沿原文，不把T误读为GB。

## 效果证据和最小采用

【离线】RankMixerID CTR提升+.58%对TRM+.65%（相同表格相对口径），sparse7.52T→2.11T。生成辅助去除QAUC增量+.05%→+.01%，额外参数约1.7%、FLOPs.5%，但没有完全等容量替代目标。【线上整体】7M DLRM→352M TRM-RankMixer，不能将活跃天数+.26%归因token模块。

定位：§方法、表1/4/5/7、线上协议。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在同一排序backbone及参数/训练预算下比较ID、gen、gen+mem、再加生成loss；按新实体/高频实体分层并统计词表漂移、存储和P99。若只靠容量提升则不支持token迁移收益。预算待确认，未运行。

代码入口核验：原文代码入口尚未逐文件核验。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/TRM-SemanticTokens-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/TRM-SemanticTokens/精读|完整精读与原文]]
