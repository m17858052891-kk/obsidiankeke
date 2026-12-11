---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2606.16214"
module_id: "module:CalibratedVariancePropagation:mechanism"
local_validation: "未运行"
---

# CalibratedVariancePropagation：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/CalibratedVariancePropagation/精读|Towards Monte Carlo Uncertainty in One Forward Pass: Calibrated Variance Propagation for Bayesian Deep Learning]]（v4）。用较准确逐层矩传播加少量无标签方差标定，近似多次后验采样。

## 输入、输出与采用边界

- 输入：权重后验均值方差、无标签校准集。
- 输出：预测均值与不确定性近似。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：履约概率不确定性和低成本置信估计储备。

## 计算与训练机制

给定权重后验，逐层传播均值与对角方差；激活用高斯矩公式，归一化/输出/LoRA/带噪query采用相应moment map。每层增加方差scale，在无标签样本上拟合Monte Carlo参考，纠正丢弃协方差后的累计误差。

采用边界：前提是已得到合理后验；匹配MC不证明后验正确或因果不确定性。标定需要一次MC成本，仍约3倍普通前向；忽略跨激活协方差。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

15从头训练模型表2：约3.02倍MAP FLOPs，距MC的KL5.5 vsStreamlining31.5；矩映射+逐层标定优于单一scale。医学选择预测AURC接近MC。

定位：§3–4、表1–2、图6。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定后验、校准样本及目标硬件，比MC、温度缩放和CVP，检验独立时间段NLL/风险覆盖曲线和端到端延迟；只拟合MC而不改善决策拒绝质量则不采用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/multimodal-ai-lab/CVP)：已回读标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/CalibratedVariancePropagation-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/CalibratedVariancePropagation/精读|完整精读与原文]]
