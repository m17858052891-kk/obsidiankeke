---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.11790"
module_id: "module:ScalingQuadrupedWorldModels:mechanism"
local_validation: "未运行"
---

# ScalingQuadrupedWorldModels：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/ScalingQuadrupedWorldModels/精读|Scaling Quadruped World Models: A 120-Million-Parameter Predictive Model of the Unitree Go2]]（v1）。用规模曲线与留出规模预测检查世界模型扩展收益，报告外推失败。

## 输入、输出与采用边界

- 输入：规模训练网格与留出配置。
- 输出：误差/成本曲线和外推诊断。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：序列与模型扩展的质量成本测量储备。

## 计算与训练机制

动作自回归世界模型条件化扫描；5种规模8–120M与4种训练暴露组成网格。拟合L=.202+.00775n^−.863+.229d^−.246，并留出最大规模检验；单独审计实际更新量与传感器投影。

采用边界：容量指数不稳定，不能直接指导业务扩参；扫描含机身高度，即使平坦亦携带状态；使用记录的未来外生扫描；动作回放不是闭环策略/因果世界模型。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

末次数据翻倍预测误差2.9%对沿用当前损失7.4%；容量指数留一宽度.035–2，修正更新代理后.051。实机9次动作回放误差8M .057、120M .064、MuJoCo .059。

定位：规模拟合、留出预测、更新审计与实机回放表。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定更新量、数据去重、序列长度及算力，留出最大配置预测后再核对；测概率质量与延迟/内存，若指数随删点改变或实景无收益则停止外推。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/Go2WorldModels/go2worldmodels.github.io/blob/a5db0e7e4f413415a63660e4ac80466e244ed79f/docs/results.html)：已取得作者固定提交的results.html结果材料；不据此声称完整训练/实机流程可复现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/ScalingQuadrupedWorldModels-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/ScalingQuadrupedWorldModels/精读|完整精读与原文]]
