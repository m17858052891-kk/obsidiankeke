---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.08084"
module_id: "module:SimulatorRankPreservation:mechanism"
local_validation: "未运行"
---

# SimulatorRankPreservation：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/SimulatorRankPreservation/精读|Formalizing and Evaluating Rank Preservation in Empirical Monte Carlo Studies of Causal Estimators]]（v1）。把仿真基准定义为数据分布与参考目标值的二元组，直接检验模拟器是否保留模型排序。

## 输入、输出与采用边界

- 输入：候选估计器、模拟器族、已知DGP/真实留出。
- 输出：排序保真度与选模后悔值审计。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：可用于uplift离线评估、履约模拟器和模型自进化的晋级标准设计。

## 计算与训练机制

每个已知DGP生成100份参考数据，分别拟合多种结果模拟器；固定条件协变量/处理配置时，用模拟器自身条件均值定义对应SACTE，避免混用另一基准真值。逐估计器测MSE排序，比较Spearman、排名提升/位移和选模后相对regret；另排除与模拟器同族的估计器或聚合投票检验对齐偏差。

采用边界：已知DGP下才能直接测排序保真；真实未知因果系统无法照搬真值。结果不说明总应剔除同族，若源模型本身合适直接估计可更好；也不是所有世界模型的统一否定。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

12设置的模拟证据：表2 ACIC-IID中OLS2模拟器排序相关All .128、排同族后.682，GB为.946/.947；N&W C,n=4302中RF为-.634/-.528，显示拟合模拟器可能反转排序。距离与排序关系对移除最差模拟器敏感，不能据分布距离小就认定选模可信。

定位：§2基准定义、§3–4六层生成/评估、§5表2–4。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先用多种已知DGP及异构模拟器交叉回放候选模型，保持数据/预算一致；记录排序、最终选择regret和同族偏好，再用独立真实留出验收。若仿真只稳定偏爱同族或无法预测留出排序，不让它独立决定晋级。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/carlosrameal/emcs-rank-preservation)：README的reproduce.py可重建固定结果；不等于重新训练模拟器或重跑原始仿真。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/SimulatorRankPreservation-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/SimulatorRankPreservation/精读|完整精读与原文]]
