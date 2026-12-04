---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2611.35121"
module_id: "decisionmodelsrerank-method"
local_validation: "未运行"
---

# DecisionModelsRerank：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/DecisionModelsRerank/精读|Decision Models as Rerankers: Matching Commercial Rerank APIs at a Fraction of the Cost]]（v1）。35数据集比较逐候选yes/no概率与整池多选概率，并用候选打乱、随机破平局和拒答计零揭示重排评测偏差。

## 输入、输出与采用边界

- 输入：固定查询、第一阶段候选文本与其排列；A接口逐候选yes/no，C接口一次给全部候选选项。。
- 输出：每候选相关性分数及重排列表；C接口概率总和为1且随竞争集合改变，不能直接视为独立事件概率。。
- 耦合依赖：候选截断长度、API具体模型版本、prompt、拒答及长度超限fallback、分数精度与平局规则。A有N次请求，C可能因长度失败退回A；价格、版本和限流均为论文当时快照。
- 接入位置：候选排序接口及顺序先验审计

## 计算与训练机制

A对每篇问是否相关，取yes概率并排序；C把所有候选置于一次多选请求，按选项概率排序。A不直接看同行候选，C有候选间竞争和输入位置线索。模型拒绝或请求失败的查询主评测记0，避免只在其愿意回答的子集打分。

评测必须同时给family mean与set mean：前者六类任务等权，后者35集等权，排名因此不同。论文对同一候选池改变顺序并随机破平局，避免把第一阶段顺序借来的收益算成新模型能力。长文裁剪、单选不支持和超长请求降级都作为实际接口行为记录。

## 效果证据和最小采用

表3：Perplexity v1.2 A、Voyage3、Cohere4Pro family nDCG@10均.540，但set mean不同；表10同Perplexity v1.3 C打乱候选后family .538→.520，95%区间−.022至−.015。表9 SciFact v1.2 C打乱掉.130、Drex Max C掉.345。表12两模型拒答/拦截为2.4%/6.8%。这些是2026年11月运行快照，不是实时产品推荐。

定位：§§3–6、8；表3、9、10、12；§4.3–4.5、§6.4/6.7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备其接口与评测负对照。首验同一候选池、同截断、同模型，对比pointwise与choice，随机化输入序并统一平局处理，报告NDCG、拒答覆盖率、序敏感和总请求成本；若增益随候选打乱消失，视为借用上游排序而非独立相关性提升。

代码入口核验：正文列出 anessbelbati/jev-rerank-bench 与 denser-org/rerank-bench-jev 等公开材料入口；未执行复现。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/DecisionModelsRerank-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/DecisionModelsRerank/精读|完整精读与原文]]
