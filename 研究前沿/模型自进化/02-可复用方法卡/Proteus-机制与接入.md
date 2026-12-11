---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2603.13235"
module_id: "module:Proteus:mechanism"
local_validation: "未运行"
---

# Proteus：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/Proteus/精读|Learning Representations for Parameter-Free Retrieval in Continual Fine-Tuning of Pre-Trained Models]]（v2）。用固定任务分布签名检索adapter，并使新adapter选择性复用旧方向。

## 输入、输出与采用边界

- 输入：各任务冻结签名、adapter与新任务特征。
- 输出：非训练检索路由及稀疏适配器组合。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：多场景adapter与持续学习路由储备。

## 计算与训练机制

每adapter用其诱导特征拟高斯签名，负对数似然=Mahalanobis+logdet；新adapter组合冻结旧rank1方向和新正交方向，弹性网约束选择。推断需每个adapter各跑一次再比较似然，不是零计算检索。

采用边界：高斯/簇分离和同批任务协议有假设；易路由数据集可能夸大增量能力。强正交可能阻断有益共享，不保证生产漂移。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【消融】去稀疏惩罚最终准确82.71→30.49，检索98.26→41.97；全不迁移78.98/87.05。检索相同也可最终准确不同；每输入成本随任务线性增长。

定位：§3.1式3–4、§3.3式11、§4.3–4.4。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定adapter库比较现有门控、冻结LDA和逐adapter签名；分别看路由正确率、下游质量和端到端成本，再单独测试稀疏复用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/zhoudw-zdw/RevisitingCIL)：原文链接指向RevisitingCIL（IJCV 2024），本次未确认Proteus官方实现。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/Proteus-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/Proteus/精读|完整精读与原文]]
