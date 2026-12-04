---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2611.40954"
module_id: "vernier-method"
local_validation: "未运行"
---

# Vernier：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/Vernier/精读|Compare Before You Pack: Single-Pass Joint Evidence Selection for Long-Term Conversational Memory]]（v1）。在固定Top32历史明细上，一次causal prefill加两层集合Attention，学习证据准入分数，再用精确背包按预算选原文。

## 输入、输出与采用边界

- 输入：当前查询、冻结检索器Top32历史turn、日期、长度与reranker分数；训练用独立合成对话的必要证据/陷阱/无答案标签。。
- 输出：选出的原始历史turn子集与准入分数，按时间排回输入冻结reader；附加无答案logit用于监督。。
- 耦合依赖：BGE-M3+TFIDF召回80、Provence筛32；Qwen3-1.7B LoRA r32，每turn编码截72token；两层33节点attention、温度head、合成537对话、阈值τ=.05和kmin2；token预算不包含所有渲染头部。
- 接入位置：历史明细集合交互、预算剪枝与顺序收益归因

## 计算与训练机制

候选带日期但不带检索名次，末尾放sentinel，一次保留原生因果mask的prefill读出32个turn和全局状态。reranker z分、距最大分、log长度、相对时间经MLP加到候选向量；无位置编码的双向集合head交流候选间更新、互补及竞争。底层仍因果，所以不是严格置换不变。

BCE与hard-trap加权、pairwise rank、间歇双shuffle一致性、无答案loss共同训练。准入p被视为证据概率代理，近似可加效用为Σ(p−τ)，长度约束下做0/1背包；p≤τ通常不选，但少于2个合格候选时退回强制选最多2条。该兜底意味着不是完全按期望效用自由拒绝。

核心可借鉴处是把候选评分校准与预算打包拆开。QUBO候选交互探针验证集选择系数0，不支持额外二阶打包必要；双向head价值主要是固定阈值和顺序稳定性，不应把所有压缩收益归给Attention。

## 效果证据和最小采用

表1–3、A7/A13：主种子LME-S 8B准确率74.8→79.4，token1449→636；27B85.4→86.2，但3种子27B均值84.9低于85.4。无双向head同τ准确率下降且token少23%，改τ=.025匹配token后8B78.6/27B87.0与Vernier差异不显著。反序All-Gold EM漂移由2.76/2.34pp降.22/.21pp。UtilMem密集证据未显著胜TopK，未过滤本地裁判差−1.58分。

定位：§§3–5、Limitations；表1–4、A7/A8/A11/A13/A17/A20/A21/A22。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：优先读其同token CausalMLP与双向head对照，直接区分集合交互、校准阈值和信息压缩。首验同窗固定候选、同标签/计算预算，比较统计汇总、无序明细MLP、集合Attention及顺序编码；阈值在开发集各自调到同保留量，再看LogLoss/校准、稀有证据召回、P99和反序稳定。若匹配预算后Attention无增益，只保留更简单校准剪枝。

代码入口核验：正文给出作者仓库 https://github.com/Beichen-Hg/Vernier；未运行代码，未独立核验仓库版本。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/Vernier-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/Vernier/精读|完整精读与原文]]
