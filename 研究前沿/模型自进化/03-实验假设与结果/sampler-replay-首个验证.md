---
type: "实验假设"
status: "待设计"
created: 2026-12-02
paper_id: "arxiv:2611.41862"
local_validation: "未运行"
---

# sampler-replay：首个验证

来源方法：[[研究前沿/模型自进化/02-可复用方法卡/sampler-replay-机制与接入]]。原文：[[研究前沿/模型自进化/01-论文原文与精读/sampler-replay/精读]]。

## 假设与对照

固定一个小 RLVR 任务、模型、rollout seed 和训练预算，只改变失配处理：SC、logits replay、hidden+logits replay，最后单独加 ATW。记录训练奖励、保留任务分数、每 token KL、崩塌比例、峰值显存、RAM/磁盘字节及端到端时间。先检查 logits-only 与 SC 数值一致。

若只提高 trainer 分数而实际 sampler 不改善，或 I/O 成本抵消稳定性收益，则不扩大；没有双引擎 RLVR 场景时只留方法储备。未运行。

## 执行条件

- 目标模型或策略：已有 RLVR 系统的训练推理失配
- 最小改动、基线与失败判据：固定小 RLVR 任务及量化 sampler，依次对比 SC、logits replay、hidden+logits，再单独加 ATW；测 sampler 保留集分数、崩塌率、I/O 和时间。若实际 sampler 不改善或 I/O 抵消收益，则留储备。
- 数据：打分时可见输入、成熟标签与时间外终审；实际表、字段、样本量和时间边界待确认。
- 预算：训练次数、种子、算力、服务SLA与费用上限待确认；先登记再运行。
- 归因：固定数据、样本、目标与预算；结构、训练、缓存和候选规模分别对照。
- 状态：**未运行**。代码版本、配置、数据划分与日志尚无；不把论文数值计为本地结果。
