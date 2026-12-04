---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01429"
module_id: "module:yuanbao-reranker15:mechanism"
local_validation: "未运行"
---

# yuanbao-reranker15：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/yuanbao-reranker15/精读|Yuanbao-Reranker v1.5: Joint Pruning of FFN Width, Attention Heads, and Layer]]（v1）。按结构切掉FFN通道、整组GQA头和层后缀，再用排序偏好与共享前缀读出来恢复小模型。

## 输入、输出与采用边界

- 输入：已训练reranker、prompt校准样本、1正3负的训练组、离线教师margin和目标宽度/头组/层数。
- 输出：固定形状的密集小reranker及其新的relevance margin。
- 耦合依赖：耦合切片正确性；原生tokenizer/readout保持；教师标签一致性；恢复数据与外层评价去重
- 接入位置：复杂reranker模型压缩和发布预算选择

## 计算与训练机制

按结构切掉FFN通道、整组GQA头和层后缀，再用排序偏好与共享前缀读出来恢复小模型。

## 机制

用4096条prompt-only校准激活RMS乘相关权重范数，给耦合的FFN gate/up行和down列打分；GQA以完整共享KV组连同query/output切片一起剪，保留residual宽度和head维度。层剪枝不是逐请求早退，而是恢复训练后只导出固定前D层。

恢复阶段仍保留完整源深度，多个前缀共享final norm和原生读出。外部8B教师的yes−no margin提供最多六个成对比较，剔除标签冲突组和间隔≤.2的近似平局，把要求间隔截断到4，用单侧hinge达到足够间隔即停止惩罚。前缀同时向当前全深输出stop-gradient对齐raw margin MSE和Bernoulli KL，后者在概率接近.5时局部权重更大。

$R(s,t)=\operatorname{mean}_{g,(a,b)}[\min(|t_a-t_b|,4)-\operatorname{sign}(t_a-t_b)(s_a-s_b)]_+$；仅保留有效且教师与标签一致、$|t_a-t_b|>.2$ 的pair。

## 接口

输入：已训练reranker、prompt校准样本、1正3负的训练组、离线教师margin和目标宽度/头组/层数

输出：固定形状的密集小reranker及其新的relevance margin

依赖：耦合切片正确性；原生tokenizer/readout保持；教师标签一致性；恢复数据与外层评价去重

## 证据与边界

Table1发布0.410B/2.370B模型，相对各自已发布Yuanbao基线参数少31.16%/41.07%，五面板平均NDCG@10×100分别69.50/71.59，下降1.46/2.04点。同形状0.382B的前缀恢复68.90比直接截断68.03高.87；但全部压缩模型都额外训练，主表正增益不能归于剪枝。某些Code面板下降超4点，平均不是每面板损失上限。

FiQA100候选、0.6B batch8端到端p50 1429.1→1039.0/940.7ms（1.38/1.52倍），4B batch8 5133.7→3463.6/3204.6ms。仅30条所选FiQA查询，尾延迟描述性；BF16 eager+SDPA计时，质量FP16。AppendixF同源/压缩模型3000pair Spearman .784、30query top1仅14相同；不能认为原始阈值直接迁移。

每个目标单次训练、源/恢复历史与merged状态有差异，缺充分等数据等训练预算的未剪模型对照。恢复仍全源深度，推理省计算不代表训练同步省。kernel时间是各核时长之和，不等于wall clock；参数FLOPs不等于显存。适合作为结构压缩与排序目标组合储备，不能宣称剪掉参数本身提高准确率。

[[研究前沿/Scaling up 与效率/01-论文原文与精读/yuanbao-reranker15/精读|全文精读]]

## 效果证据和最小采用

Table1发布0.410B/2.370B模型，相对各自已发布Yuanbao基线参数少31.16%/41.07%，五面板平均NDCG@10×100分别69.50/71.59，下降1.46/2.04点。同形状0.382B的前缀恢复68.90比直接截断68.03高.87；但全部压缩模型都额外训练，主表正增益不能归于剪枝。某些Code面板下降超4点，平均不是每面板损失上限。 FiQA100候选、0.6B batch8端到端p50 1429.1→1039.0/940.7ms（1.38/1.52倍），4B batch8 5133.7→3463.6/3204.6ms。仅30条所选FiQA查询，尾延迟描述性；BF16 eager+SDPA计时，质量FP16。AppendixF同源/压缩模型3000pair Spearman .784、30query top1仅14相同；不能认为原始阈值直接迁移。

定位：§2–4；Tables1–5；AppendicesA–F。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定恢复数据和训练步数，比较未剪后续训练、随机结构剪枝、激活权重剪枝、直接截断及前缀恢复；按同参数/实测延迟配对。分别报告逐领域NDCG、候选margin校准、阈值迁移误差、完整query P50/P99/吞吐和恢复算力。若改善仅来自后续训练、某关键领域损失被平均掩盖或省FLOPs不降实际延迟，则拒绝该压缩形状。未运行。

代码入口核验：原文声明发布两个checkpoint；本轮未核下载工件或运行，代码/权重可用性不能据声明视为复现完成。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/yuanbao-reranker15-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/yuanbao-reranker15/精读|完整精读与原文]]
