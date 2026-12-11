---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.01381"
module_id: "module:SelfConsistentLookaheadMarginals:mechanism"
local_validation: "未运行"
---

# SelfConsistentLookaheadMarginals：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/SelfConsistentLookaheadMarginals/精读|Self-Consistent Mixture Marginals for Lookahead Active Learning and Experimental Design]]（v1）。前瞻假设重训的条件分布应对其自身混合边际评分，避免把边际漂移误算为信息增益。

## 输入、输出与采用边界

- 输入：候选假设条件预测、权重及目标样本。
- 输出：自洽信息分与边际漂移诊断。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：主动学习、样本选择和自动实验价值估计；可支持缩样后保留对目标任务有信息的样本。

## 计算与训练机制

对候选x的假设结果a有权重w及条件q，用qbar=Σwq计算Σw KL(q||qbar)。改用独立参考m时，期望KL额外含KL(qbar||m)非负漂移；熵差则含可正可负偏移，两者不再等价。重用同一条件bank作边际无额外refit；若所有候选漂移恰为常数，排名不变，不能宣称所有旧估计都错。有限MC自包含混合还带来有界的下偏和样本复用权衡。

采用边界：自洽不保证条件后验和假设结果权重正确，也不保证所有任务提升；区间为未多重调整的配对区间。迁移到推荐选样要核标签空间、目标分布和refit成本。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

表1固定refit仅改边际，CIFAR scratch平均准确+2.13pp[1.19,3.08]，warm-start−.20pp[−1.98,1.58]无确定优势；8个KL比较6个改善、4个熵差比较均改善。基因实验另固定总预测样本400，应与固定条件比较区分。作者明确refit每轮100k–300k训练member-steps，未声称比零重训策略等算力更优。

定位：§3式4–5及分解；§4银行复用；§5表1。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：冻结相同假设refit和权重，仅比较旧边际/独立bank/自身混合边际的候选排序；独立标签预算回放测目标风险与总算力。若漂移与排序无关或等总预算不优，则不引入昂贵前瞻。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；原文引用的基线/数据仓库不等于作者已开源，未执行代码。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/SelfConsistentLookaheadMarginals-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SelfConsistentLookaheadMarginals/精读|完整精读与原文]]
