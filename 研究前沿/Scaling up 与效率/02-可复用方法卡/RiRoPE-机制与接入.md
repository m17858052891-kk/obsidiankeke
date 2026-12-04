---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2611.37952"
module_id: "rirope-method"
local_validation: "未运行"
---

# RiRoPE：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/RiRoPE/精读|Native Position Reindexing for Sparse Attention]]（v1）。按每query选中token的原序连续重编号，使RoPE相对距离受注意力预算约束；配套块结构/共享KV旋转复用以支持训练。

## 输入、输出与采用边界

- 输入：原序列、每query稀疏选择map、固定KV块及继续预训练数据。。
- 输出：使用压缩相对位置的稀疏attention输出；不改变选中token集合，也不保留被跳过原间隔。。
- 耦合依赖：OLMo3-7B的8个global层换LogGate稀疏attention，其余24层4Kwindow；两阶段各50B token CPT；块MHA或同query共享KV/selection的多头才能摊销旋转。
- 接入位置：稀疏注意力所选 token 的相对位置编码

## 计算与训练机制

对query i的可见集合按原序编号π_i，分数用q_iᵀR(π_i(j)−π_i(i))k_j，最大距离B−1。原空洞被压缩，保留次序而不保留真实时间/距离。普通每query重转key需O(LBD)中间量；块MHA把key只作块内位置旋转，遍历选中块时对query累计R(b)，复用tensor-core矩阵乘。MQA/MLA共享选择则同query跨head复用旋转。

native训练与推断切换分开：主模型同时训练稀疏selector和backbone，selector用NoPE，attention用RiRoPE；LogGate选择项logsoftmax加log已选块数，避免块数变化引入self-block偏置。只在推断改RoPE不会自动得到训练过的距离行为。

## 效果证据和最小采用

PDF§4表2–3：64K RULER RiRoPE80.24、SparseRoPE74.10、SparseNoPE78.86；512K72.17对NoPE70.63。64K HELMET NoPE49.20高于RiRoPE47.37；256K五类HELMET51.13对45.99，但排除RAG/rerank。图4同NoPEindexer训练RiRoPE较仅推断切换在64K高15.39。

定位：PDF§§3–5，表1–3、图4–6；HTML在表1处截断，实验后半以完整PDF核验。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备其选择集合与位置几何联合训练对照。首验固定selector、输入预算和训练步数比原位置、NoPE、仅推断重编号、原生重编号；加时间间隔特征审计丢失空洞的代价，报告长距检索/校准与时间外推，若只在忽略真实时间的任务有效则不迁移到等待时长建模。

代码入口核验：已核完整PDF及其算法，未执行训练或kernel；不把HTML截断误记为全文不可读。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/RiRoPE-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/RiRoPE/精读|完整精读与原文]]
