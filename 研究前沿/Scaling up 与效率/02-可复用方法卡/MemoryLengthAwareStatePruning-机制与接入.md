---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.12939"
module_id: "module:MemoryLengthAwareStatePruning:mechanism"
local_validation: "未运行"
---

# MemoryLengthAwareStatePruning：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/MemoryLengthAwareStatePruning/精读|Beyond the Calibration Window: Memory-Length-Aware State Pruning for Linear Attention]]（v1）。修正短校准窗口低估长记忆注意力头价值的问题，再分配有限状态容量。

## 输入、输出与采用边界

- 输入：冻结衰减线性注意力与校准序列。
- 输出：预算内剪枝头容量与通道集合。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：长序列线性注意力压缩与容量分配，需先确认序列模型结构匹配。

## 计算与训练机制

保留共享Q/K通道；由平均衰减估每头τ，Fisher按c=1/[1−τ/(2W)(1−exp(−2W/τ))]校正头间重要性，头内排序不变；每头留最小32通道，16通道一块全局按边际价值分预算。

采用边界：衰减模型忽略跨项相关与多通道联删交互，最小容量缓解但非消除；量化修正形式不同，不能照搬。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

GDN1.3B保留30%时检索均分Fisher33.80→38.88，与32K校准38.86相当；2K PPL18.88→18.95略差。A100 batch256端到端解码2.03×，并非所有batch统一增益。

定位：§3式7–10、表1–2、效率表4。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同冻结模型固定总状态、最小头容量和校准token数，比较均匀/Fisher/校正Fisher及长校准参照；测长延迟检索、logloss、P95延迟和显存；只有短期指标好而长程退化则否定。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/camail-official/LinearAttentionPruning)：该入口README对应The Key to State Reduction in Linear Attention，属于引用相关实现，未确认本篇记忆长度校正及Fisher分配实现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/MemoryLengthAwareStatePruning-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/MemoryLengthAwareStatePruning/精读|完整精读与原文]]
