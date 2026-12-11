---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.03672"
module_id: "module:QuadraticFeatureLearningScaling:mechanism"
local_validation: "未运行"
---

# QuadraticFeatureLearningScaling：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/QuadraticFeatureLearningScaling/精读|Neural Scaling Laws and Feature Learning in Quadratic Neural Networks]]（v2）。在可解二次随机特征模型中分离特征学习对scaling指数、前因子和参数—数据对称性的作用。

## 输入、输出与采用边界

- 输入：数据谱、样本量、随机特征数和小扰动强度。
- 输出：可解测试损失修正与适用边界。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：scaling实验的参数量×数据量二维设计与解释储备；具体业务落点待确认。

## 计算与训练机制

由高斯输入幂律协方差谱及线性teacher起步，在参数上增加小κ二次meta-feature项；展开期望测试损失E[L]=E[L0] × (1+κ²F)+O(κ⁴)，分别考察T/N、谱指数、meta-feature和噪声/ridge。理论计算的是小扰动、ridgeless大维极限，不是深网络经验拟合。干净标签下F可只依T/N，改变前因子而不改变指数，但其正负与N↔T对称性取决于构造。

采用边界：仅核定理陈述、设定与数值对应，未逐行证明；不能据此预报实际推荐网络scaling指数或保证特征学习总有益。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

§4闭式修正及§5表1明确Id与Ω两构造差异；有限规模数值对闭式最大规模约7%误差、阈值附近可15%。图像输入保留相同协方差的高斯近似能解释趋势，幅度仍有偏差；Ω在部分设置反而增大测试损失。

定位：§3式4–16；§4定理/推论；§5表1、图2/5及数值边界。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在冻结数据口径下分别扩大参数与样本，拟合多区间质量曲线并比较局部斜率/前因子；保留相同计算量对照。若幂律区间不足或噪声主导，不强行外推。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；原文引用的基线/数据仓库不等于作者已开源，未执行代码。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/QuadraticFeatureLearningScaling-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/QuadraticFeatureLearningScaling/精读|完整精读与原文]]
