---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.05815"
module_id: "module:RSInfer:mechanism"
local_validation: "未运行"
---

# RSInfer：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/RSInfer/精读|RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement]]（v1）。把模型服务的可改逻辑与持久GPU状态分开，用事务和冷启动核验追踪试验。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：自动实验工件追踪、热/冷一致性和服务优化储备。

## 计算与训练机制

unit manifest声明state/logic及依赖，代理句柄重绑定与逆序undo；按地址/值绑定选择reload/recapture/refit/restart级别，所有rank暂停后Commit再Resume。代码、配置、依赖、拓扑、权重、硬件组成identity；重要候选另行冷启动核验。

采用边界：64bit hash前缀不是数学唯一性；恢复identity不代表清空驻留状态。有界模型检验不保证任意规模活性；实验节约对重启基线部分为建模估计；需服务框架重构而非独立小插件。

## 效果证据和最小采用

【工程机制】4743有界TLA状态、17种植入mutant、59重放测试；95次4GPU更新中位5.18s，热引擎能通过但冷验证355次全失败的改动被发现。单GPU1–2.22s仅代码/配置，55.6GiB权重refit26.6s。

定位：§4.1–4.3、§6.3/6.4、表3。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先在离线沙箱用同工件冷/热启动和批量/单条推断对照，记录有效配置、依赖、权重hash与输出差异；如只热态有效或状态不可复现则拒收，不自动更改生产框架。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/open-agent-infra/RSInfer；https://github.com/alibaba/atrex-kernel-agent；https://github.com/deepseek-ai/EPLB；https://github.com/deepseek-ai/FlashMLA。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/RSInfer-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/RSInfer/精读|完整精读与原文]]
