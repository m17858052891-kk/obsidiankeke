---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2609.29973"
module_id: "module:EvoRecReasoning:mechanism"
local_validation: "未运行"
---

# EvoRecReasoning：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/EvoRecReasoning/精读|Learning Better Reasoning for Generative Recommendation with Semantic IDs]]（v2）。用目标SID似然增量挑选训练推理轨迹，再用合法beam中的NDCG优化。

## 输入、输出与采用边界

- 输入：用户历史、训练目标SID、同一教师生成的N个推理。
- 输出：选中的SFT样本与排序感知生成策略。
- 耦合依赖：依赖冻结打分器、SID语言对齐、合法目录trie；目标只在训练评分可见。
- 接入位置：序列推荐的合成训练数据筛选与生成候选训练。

## 计算与训练机制

先做语言↔SID与next-item对齐。Delta=logP(target|history,reason)-logP(target|history)，取N个中最大且正者SFT；随后每个推理用trie beam得到目标rank，以1/log2(rank+1)@10为GRPO奖励。

采用边界：单表未报训练方差；冻结打分器偏好不等于真实推理正确性。ExactMatch段落文字与式6的top1定义有不一致，按公式标注，不复制错误。

## 效果证据和最小采用

【固定N5候选消融】Games NDCG10随机.0587、首个正效用.0594、最佳.0746；beam训练.0746对采样.0570，但同时改变奖励可用性。目标NDCG优于ExactMatch.0561。原文声称比.0594高37.1%算术不符，实际约25.6%；采用表值。

定位：§3.2–3.4、表3–8。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定相同N个样本，比较随机、首个过阈值、最高效用、无推理等token预算；留出未来用户/时间检查效用排序是否泛化。不得用测试目标选推理。预算待确认，未运行。

代码入口核验：原文代码链接待逐文件核验。 原文代码线索：https://github.com/mengdanzhu/evo-rec。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/EvoRecReasoning-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/EvoRecReasoning/精读|完整精读与原文]]
