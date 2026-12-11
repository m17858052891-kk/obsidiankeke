---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.12461"
module_id: "module:VR-WhitenLoRA:mechanism"
local_validation: "未运行"
---

# VR-WhitenLoRA：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/VR-WhitenLoRA/精读|Variance-Restored Associative Right-Whitening for Continual Low-Rank Adaptation of Large Language Models]]（v1）。给历史激活低秩统计补回遗漏的对角方差，再对白化LoRA输入方向。

## 输入、输出与采用边界

- 输入：历史激活二阶草图、当前任务、LoRA。
- 输出：可合并适配权重和小型统计状态。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：序列大模型增量LoRA与遗忘控制，模型采用LoRA时可检验。

## 计算与训练机制

每块四共享输入流保存FD草图F和裁剪后逐坐标二阶矩v；残差ρ=[v−diag(FᵀF)]+，Σ帽=FᵀF+diag(ρ+γ)。薄SVD把右白化结合进可训练A，再静态合并BA；每任务后无梯度pass更新统计。

采用边界：等距保证针对近似Σ，不是实际全部历史分布；旧草图可能陈旧，保护与可塑性有取舍；不存原文样本不意味着隐私保证。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

8B TRACE后GSM8K66.4对IncLoRA26.6、未恢复草图低6.2–7.8pp；但15任务AA80.58低于IncLoRA81.53。状态211.2MiB对dense30.5GiB；step开销≤.6%不包含统计pass，总wall time多7.3–16.7%。

定位：§3.3式2–4、算法1、表1–4、§4.4。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同父模型、任务顺序、rank与总训练预算，比较增量LoRA、低秩草图、加对角残差；测新任务收益、历史logloss、状态内存和含统计更新总耗时；收益只来自额外预算则否定。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/legend91019/VR_WhitenLoRA)：已核README的论文身份、方法与复现说明，未执行或逐文件核验。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/VR-WhitenLoRA-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/VR-WhitenLoRA/精读|完整精读与原文]]
