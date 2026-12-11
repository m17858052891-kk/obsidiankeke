---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.12933"
module_id: "module:PoissonAttentionInitialization:mechanism"
local_validation: "未运行"
---

# PoissonAttentionInitialization：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/PoissonAttentionInitialization/精读|Poisson-Kernel Attention Initialization for Sparse MoE Pretraining]]（v1）。用全深度多尺度旋转位置偏置及方差匹配，让稀疏专家从初始阶段收到上下文信号。

## 输入、输出与采用边界

- 输入：RoPE稀疏MoE、序列长度与标准投影。
- 输出：多尺度可训练Q/K偏置和输出缩放。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：大序列MoE预训练的初始化、梯度饥饿诊断；业务结构匹配待确认。

## 计算与训练机制

RoPE前设共享键偏置(a,0)，各头查询偏置exp(−τhθf)倍键偏置；τh按频率范围几何分布，得到近似Poisson距离核；输出投影按有效池化token数缩放γ=min(1,sqrt(Nh/Nu))，所有层初始化。

采用边界：测试AdamW+RoPE+MLA稀疏MoE；没有证明GQA/MHA或其他优化器同收益。增加可训练偏置，非完全零结构变更；token节省不等于实际总成本节省。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

5B总/.24B激活MoE在20k步loss2.7001对Base2.7863，达到Base末点少39%tokens；表2等6k步Cauchy2.9382与Poisson2.9394接近，支持全层多尺度先验而非核形式唯一优势。

定位：§2、算法1/式6–13、表1–2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定MoE参数量、数据、训练步数与优化器，做无偏置/零偏置/全深度多尺度+方差缩放消融；测同token质量、浅层消融贡献、梯度和时耗；若只恢复范数不恢复质量则否定。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/marin-community/marin/issues/8818)：该链接是Marin的Attention gate问题讨论，不是本篇Poisson初始化的官方实现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/PoissonAttentionInitialization-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/PoissonAttentionInitialization/精读|完整精读与原文]]
