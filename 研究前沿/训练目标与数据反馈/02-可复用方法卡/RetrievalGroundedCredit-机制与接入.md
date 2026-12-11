---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2609.29983"
module_id: "module:RetrievalGroundedCredit:mechanism"
local_validation: "未运行"
---

# RetrievalGroundedCredit：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/RetrievalGroundedCredit/精读|From Interests to Semantic IDs: Retrieval-Grounded Credit Assignment for Generative Recommendation]]（v2）。将辅助检索的奖励定位到实际召回目标的兴趣语句，缓解最终SID奖励全零。

## 输入、输出与采用边界

- 输入：同历史多轨迹、冻结目录retriever、最终SID与兴趣行token映射。
- 输出：分token优势与生成推荐策略。
- 耦合依赖：检索器质量与catalog固定；训练结果标签不可进推理输入。
- 接入位置：候选生成和多步推荐训练的信用分配模块。

## 计算与训练机制

分别标准化SID exact、trace合法、retrieval hit奖励。SID优势覆盖全响应，trace只覆盖思考，检索正优势只均分命中兴趣行；负轨迹均分全部兴趣行。概率比在SID区用与采样一致的trie约束分布，PPO+参考KL训练。

采用边界：每条兴趣文本越长回传token越多，行权重和token归一化耦合；检索代理可能被迎合。未证明预测收益等于净完单增益。

## 效果证据和最小采用

【三种子匹配】Games NDCG10 SID+trace .0493，广播检索.0559，兴趣块.0610，命中行.0796；Office和Industrial顺序相同。末期37.8%/37.7%/19.6%的SID无信号组被激活。训练与InterestRecall评估同retriever，只证明对该评分器优化；oracle兴趣选择不是可部署结果。

定位：§3.3式2–7、§4.3表5、§4.4表6及oracle分析。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同rollout/奖励/budget比较全响应、兴趣块、命中行；冻结第三方检索器作独立测试并检查长度混杂、终局指标及无信号比例。预算待确认，未运行。

代码入口核验：原文代码链接待逐文件核验。 原文代码线索：https://github.com/YuFan-Microsoft/Retrieval-Grounded-Credit-Assignment-for-Generative-Recommendation。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/RetrievalGroundedCredit-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RetrievalGroundedCredit/精读|完整精读与原文]]
