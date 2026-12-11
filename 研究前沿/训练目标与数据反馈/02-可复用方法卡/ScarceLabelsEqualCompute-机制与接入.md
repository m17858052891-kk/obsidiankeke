---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.02929"
module_id: "module:ScarceLabelsEqualCompute:mechanism"
local_validation: "未运行"
---

# ScarceLabelsEqualCompute：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/ScarceLabelsEqualCompute/精读|Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets]]（v1）。用预训练损失是否用标签×是否用全数据的2×2设计，揭示短期学习速度与长期终点可能相反。

## 输入、输出与采用边界

- 输入：固定可用标签预算、未标数据与训练步骤。
- 输出：可归因的预训练及下游质量—成本曲线。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：序列预训练、数据缩采及scaling的公平实验设计；先拆开数据量、标签使用和计算量。

## 计算与训练机制

统一对比损失，SimCLR每图自成组、SupCon按类成组、SupCon+U对有标数据按类其余自成组。固定梯度步数构造标注子集/全图池及无监督/监督四臂；下游分别全标签oracle probe、真实可用标签probe与fine-tune，调参还要扣验证标签预算。模型和数据覆盖两轴独立，评价协议也作为控制变量。

采用边界：图像增强和监督对比特性不能直接等同交易序列；equal steps也非所有架构严格equal FLOPs。三至五seed粗估方差，单seed结果不可当稳定增益。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

CIFAR10 10%标签970步SupCon领先13.3pp，97,000步反落后6.6pp。9,700步全标签probe把SupCon+U排前1.9pp，而实际5k标签可选微调配方排后1.8pp[1.4,2.2]。长训及FixMatch对照限制了“标签必须用于预训练”的结论；部分第二阶段设置按测试准确挑选，论文明确探索性，不能当无泄漏可部署调参证据。

定位：§3表2及统一损失；§4–6；表4、6–9；多重比较协议。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同特征时点/自然分布终测，用全样本/保护覆盖的子样本×监督/自监督预训练2×2，分别等步数与等计算，下游调参仅用可用标签；测成熟目标LogLoss、长尾切片和总成本。若优势仅来自更多训练或oracle标签则否定模块收益。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/MahmoudAlyosify1/scarce-labels-contrastive)：已回读仓库标题与README确认论文对应及入口；未逐文件核验、未执行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/ScarceLabelsEqualCompute-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ScarceLabelsEqualCompute/精读|完整精读与原文]]
