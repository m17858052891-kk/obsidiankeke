---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.06167"
module_id: "module:WaitingForGodel:mechanism"
local_validation: "未运行"
---

# WaitingForGodel：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/WaitingForGodel/精读|Waiting for Gödel: Do Self-Improving Agents Improve at Improving?]]（v1）。用编辑者交换实验区分任务解提升与改进能力提升。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：自动模型研究闭环的收益归因与评估。

## 计算与训练机制

固定同一目标、同一历史和编辑预算，让初始/进化editor各做3次独立修改；在3个跨分数目标上比较编辑后reward差，分开记录生成token。

采用边界：editor按后代成绩挑选，目标来自同档案，3次重复有限；completion token不含prompt；只修改harness，不能推出权重学习/其他资源下RSI不可能。

## 效果证据和最小采用

【负面/受控】进化editor优势多为正但不稳定区分0，主要节省token；复做Hyperagents时，给初始prompt补评估日志路径和明确改进目标，原有大差距明显缩小直至中位数相近。

定位：§3.2/3.4、§4.3/4.4、§6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：冻结多个模型checkpoint和可见实验历史，让旧/新研究器在相同数据与资源下各给改动，独立封存评估；区分候选质量、有效改动率、总成本和被改模型初始强弱；若优势只来自信息不对称则否决。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/Aider-AI/polyglot-benchmark；https://github.com/theredbluepill/arc-interactive；https://github.com/aiming-lab/RSI-Exam；https://github.com/SWE-agent/mini-swe-agent。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/WaitingForGodel-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/WaitingForGodel/精读|完整精读与原文]]
