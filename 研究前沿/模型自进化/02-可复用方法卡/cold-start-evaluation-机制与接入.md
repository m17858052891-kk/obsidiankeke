---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.00540"
module_id: "module:cold-start-evaluation:mechanism"
local_validation: "未运行"
---

# cold-start-evaluation：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/cold-start-evaluation/精读|Predicting LLM Benchmark Performance from Few Labels: LLM-Rated Item Difficulty and Hierarchical Shrinkage for Cold-Start Evaluation]]（v1）。用文本难度先验和分层logit校正预测少量已测模型的未测表现；高预算收益依赖跨模型共享题目结果。

## 输入、输出与采用边界

- 输入：历史模型名和题级二元结果、待评题目文本、当前benchmark已揭示的各模型-题目结果。
- 输出：未揭示模型-题目正确概率及随预算变化的预测。
- 耦合依赖：跨benchmark隔离；可缓存外部难度rating；明确共享标签矩阵覆盖度；另设未调参外层benchmark
- 接入位置：自动评测预算规划与候选模型低样本预估

## 计算与训练机制

用文本难度先验和分层logit校正预测少量已测模型的未测表现；高预算收益依赖跨模型共享题目结果。

## 机制

logit由半权重模型名/题长先验、LLM题目难度rating及benchmark/subject/item三种标量偏移相加。先验的benchmark训练偏置学完丢弃，使模型名网络主要学相对强弱；rating只看截断题目，不看模型或结果，按领域手设权重。三种偏移用已揭示结果做带零中心惩罚的一维logistic Newton更新。item偏移借其他模型在相同题目上的结果，不能在只有单模型评测时假定可用。



## 接口

输入：历史模型名和题级二元结果、待评题目文本、当前benchmark已揭示的各模型-题目结果

输出：未揭示模型-题目正确概率及随预算变化的预测

依赖：跨benchmark隔离；可缓存外部难度rating；明确共享标签矩阵覆盖度；另设未调参外层benchmark

## 证据与边界

13个伪隐藏DEV benchmark、819模型×benchmark对，预算0/1/3/7/15/31，Brier ALC权重固定。Table1层级均值.229、仅三偏移.212、无rating.210、完整.194；预算0 .245→.221主要由rating，预算31移除item偏移.166→.195。两个模型/benchmark的20次子采样中完整.214 vs层级均值.227，优势明显缩小；不能将全模型密集共享标签收益当单模型少样本收益。

rating对知识题相关高（ikp .91、mmlupro .59），agentic tau2为-.07，多模态mtbbench-.09；这些领域权重设0。关键限制：阻尼、惩罚强度和领域权重就在同13个DEV上选择，报告仍是这些DEV；没有独立最终竞赛测试结果。

本轮作为评估先验储备而非已证明跨新领域的性能预测器。题目只读前3000字符使长agent任务不可区分，领域分类也是模型输出。外部rater成本/失败中性回退及预训练污染未消除。均方概率预测改善不等于可靠选出最佳候选或置信认证。

[[研究前沿/模型自进化/01-论文原文与精读/cold-start-evaluation/精读|全文精读]]

## 效果证据和最小采用

13个伪隐藏DEV benchmark、819模型×benchmark对，预算0/1/3/7/15/31，Brier ALC权重固定。Table1层级均值.229、仅三偏移.212、无rating.210、完整.194；预算0 .245→.221主要由rating，预算31移除item偏移.166→.195。两个模型/benchmark的20次子采样中完整.214 vs层级均值.227，优势明显缩小；不能将全模型密集共享标签收益当单模型少样本收益。 rating对知识题相关高（ikp .91、mmlupro .59），agentic tau2为-.07，多模态mtbbench-.09；这些领域权重设0。关键限制：阻尼、惩罚强度和领域权重就在同13个DEV上选择，报告仍是这些DEV；没有独立最终竞赛测试结果。

定位：§2–5；Eq1；Tables1–3。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：按benchmark完整外层留出，并在内层一次性锁定rating权重/阻尼；比较层级均值、仅偏移、仅难度、完整，以及1/2/多模型共享标签条件。报告Brier、排序选优regret、区间覆盖及rater总成本；截断/失败率单列。若只在调参DEV或密集其他模型标签下有效，不将其替代真实评测。未运行。

代码入口核验：原文给 https://github.com/HettyPatel/NeurIPS-Predictive-AI 并说明缓存DEV无需API；本轮未核仓库内容、未运行。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/cold-start-evaluation-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/cold-start-evaluation/精读|完整精读与原文]]
