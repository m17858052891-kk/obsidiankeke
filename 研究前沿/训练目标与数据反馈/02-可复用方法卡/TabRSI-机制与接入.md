---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2604.18966"
module_id: "module:TabRSI:mechanism"
local_validation: "未运行"
---

# TabRSI：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/TabRSI/精读|TabRSI: Recursive Self-Improvement of Tabular Language Models via Stratified Group Contrast Optimization]]（v3）。合成表格按独立评分池分高低组，平均log比后再做偏好优化。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：训练样本合成和反馈质量迭代储备。

## 计算与训练机制

每轮RF真实/合成辨别器重训，reward=1−2|.5−p(real)|，独立alignment pool按reward分层；SGCO使用两组平均policy/reference log比之差Delta，主loss=sigmoid(−Delta)，非logsigmoid；更新生成器再刷新scorer。

采用边界：reward奖励模糊非高真实概率；DCR近真实可能记忆训练行，MIA近.5不等于隐私保证；固定round平稳收敛分析不保证递归全流程改进。

## 效果证据和最小采用

【对照】Adult Wasserstein .0585→.0278，随机分组.0564；泄漏评分可降至.0183但MIA .6609、下游AUC .904，独立池MIA .5094/AUC .920。相关结构平均未改善60.76→60.70。

定位：§3.2/3.3/3.5、§5.2–5.4、§6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：优先固定真实评估集，独立划分scorer训练、样本排序和测试；匹配优化量比较随机分组、DPO、SGCO，同时检查下游收益、尾部相关性和记忆泄漏；距离更好但下游不升则不采用。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/TabRSI-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TabRSI/精读|完整精读与原文]]
