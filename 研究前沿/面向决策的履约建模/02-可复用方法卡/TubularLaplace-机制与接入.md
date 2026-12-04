---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2512.24381"
module_id: "module:tubularlaplace"
local_validation: "未运行"
---

# TubularLaplace：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/TubularLaplace/精读|Tubular Low-Rank Laplace Approximations for Bayesian Neural Networks]]（v3）。从单checkpoint构造全网低秩曲率方向上的Gaussian扰动，并可沿有限路径混合，检验横向采样和纵向混合各自贡献。

## 输入、输出与采用边界

- 输入：已训练MAP权重、训练子集用于Hessian-vector products和BN统计、验证集、横向rank/尺度/路径长度与MC样本数。
- 输出：低秩权重采样的预测概率均值和函数方差；非精确Bayesian后验或全预测方差。
- 耦合依赖：HVP/Lanczos与全网参数访问；训练/验证隔离的尺度选择；BN重校准成本；明确prior与likelihood尺度；同checkpoint匹配对照
- 接入位置：单模型校准、置信分桶与低成本不确定性诊断；是否支持拒绝或补数需独立验

## 计算与训练机制

从单checkpoint构造全网低秩曲率方向上的Gaussian扰动，并可沿有限路径混合，检验横向采样和纵向混合各自贡献。

**要回答的问题：** 已有模型只做后验近似，是否比同checkpoint温度缩放或单中心低秩扰动更能改善校准和错误识别？

**输入：** 已训练MAP权重、训练子集用于Hessian-vector products和BN统计、验证集、横向rank/尺度/路径长度与MC样本数。

**输出：** 低秩权重采样的预测概率均值和函数方差；非精确Bayesian后验或全预测方差。

**潜在用途：** 单模型校准、置信分桶与低成本不确定性诊断；是否支持拒绝或补数需独立验。

**接入依赖：** HVP/Lanczos与全网参数访问；训练/验证隔离的尺度选择；BN重校准成本；明确prior与likelihood尺度；同checkpoint匹配对照。

## 当前正文已收窄的贡献

abs题录仍写Tubular Riemannian Laplace Approximations；v3全文标题是 **Tubular Low-Rank Laplace Approximations**。以下按正文当前版本理解：不是精确Riemannian transport、MCMC或单个全局后验的二阶展开，而是单checkpoint附近的低秩采样近似。

正谱cross-entropy Hessian HVP通过Lanczos选出rank-$k$ 数据敏感方向 $N_0$，不是直接算Fisher/GGN。初始路径方向在其正交补；每步沿方向前进，再减掉该方向正交的mini-batch平均CE梯度。校正不含prior梯度。实现限制步长，更新切向后将旧 $N$ 投影到正交补并QR，不重新分解局部曲率。

$$N_{t+1}=\operatorname{qf}[(I-v_{t+1}v_{t+1}^\top)N_t],\qquad \theta^{(r)}=\gamma_t+\beta_\perp N_tL_{\perp,t}z_r,\quad z_r\sim N(0,I),\ t\sim\mathrm{Unif}\{0,\ldots,T-1\}.$$

精度因子的第i个对角为 $[\max\{\hat\lambda_i+n_{t,i}^\top\Lambda_{prior}n_{t,i},10^{-6}\}]^{-1/2}$。固定MAP曲率、移动prior投影；曲率用mini-batch平均CE，prior来自5000样本累积likelihood拟合，尺度并未严格匹配，验证选取 $\beta_\perp$ 等参数是tempering。均匀anchor权重不代表相同局部后验证据。

![[研究前沿/面向决策的履约建模/01-论文原文与精读/TubularLaplace/assets/TubularLaplace-spine.png|原文图1：离散路径与横向扰动示意]]

图为机制示意，不是观察到精确低损流形的证据。附录A.4显示校正项使局部一阶损失变化减少，但路径项仍可使总变化为正；没有训练或验证损失单调保证。实际sine路径违背近MAP低损条件，论文当前版本已承认，不能用其混合收益验证低损几何解释。

## 应把横向与纵向效果拆开

采样后用非线性网络预测，含BN时每次需FixBN。CIFAR100默认rank30、40anchor、25draw、每draw25训练batch重校准。表1五独立checkpoint平均：TRL/MAP+TS NLL=.951/.960、ECE15=.013/.028；ensemble NLL=.805、accuracy=.779，均明显更优。TOP-label ECE优势不等于全校准/识别优势，classwise ECE稍偏MAP+TS、last-layer LLA的OOD AUROC更高。

表3CIFAR单中心/全路径NLL=.958/.956；小样本微调后两者与endpoint单中心NLL均约.647，完整混合函数方差更高，但未建立相对endpoint的实质NLL/Brier提升。ImageNet同一checkpoint十随机划分的tube ECE下降，但温度缩放NLL和ECE更低；这些划分不是十个独立训练模型。

P.6以匹配head Gram的随机子空间保留完整投影prior，固定rank/BN/样本和独立尺度网格。曲率方向K的ECE五checkpoint均更低，均值差−.0221、t区间[−.0425,−.00167]；随机方向RB的NLL五个均数值更低，差区间跨零。这个对照已看过test后做，属于探索性，不能仅摘ECE说方向普遍最优。它还改了full projected precision等条件，不能与主表差归为spine贡献。

## “单次训练”不等于便宜推断

ResNet18 rank30 fp32 frame约1.35GB，缓存40frame约54GB host内存；ResNet50 rank30约3.1GB、rank100约10.2GB。fresh curvature又增加约89分钟。每次draw的BN重校准和网络前向也必须计入。五模型ensemble训练倍数不能直接替换总生命周期成本。

官方v3 supplement包含提交期匿名源码快照、表格映射和有限冻结结果，但不含checkpoint、完整历史和大日志。README明确论文clean实验使用rolling FixBN，当前runner默认reset；复现需显式设置，不能把默认执行当作论文版本。此处仅静态读文档，未跑代码。


## 适用与拒绝边界

目前只研究单basin低秩支撑，漏掉跨basin/训练弱识别但测试敏感方向。无精确后验质量保证，ECE依赖分桶；路径混合收益随训练状态变化。新增复杂度需超过简单温度缩放，不能仅因视觉几何解释采用。

**一手证据：** CIFAR100表1TRL ECE=.013、MAP+TS=.028，但ensemble的NLL/准确率更优；表3完整spine与单中心NLL接近，ImageNet温度缩放更优，匹配先验随机方向在五checkpoint的NLL均数值更低。 定位：§4式1–6与算法1；§6表1–3；附录A.4、H/I/J、L/M、P.6表42；官方v3代码附件README。

**首验：** 固定checkpoint、先验、rank、BN处理与调参预算，对比温度缩放、MAP中心tube、完整spine及匹配先验随机方向；若spine只增参数/预测方差而不改NLL或错误识别，则不引入路径混合。 状态：未运行。

**代码范围：** 已从arXiv当前v3的ancillary入口保存原始10.8MB zip及校验hash，提取只读README与目录清单；快照无git历史但作者声明为提交期导出。未验证全部源码和checkpoint、未运行实验。

[[研究前沿/面向决策的履约建模/01-论文原文与精读/TubularLaplace/精读|完整精读与原文]]

## 效果证据和最小采用

CIFAR100表1TRL ECE=.013、MAP+TS=.028，但ensemble的NLL/准确率更优；表3完整spine与单中心NLL接近，ImageNet温度缩放更优，匹配先验随机方向在五checkpoint的NLL均数值更低。

定位：§4式1–6与算法1；§6表1–3；附录A.4、H/I/J、L/M、P.6表42；官方v3代码附件README。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定checkpoint、先验、rank、BN处理与调参预算，对比温度缩放、MAP中心tube、完整spine及匹配先验随机方向；若spine只增参数/预测方差而不改NLL或错误识别，则不引入路径混合。

代码入口核验：已从arXiv当前v3的ancillary入口保存原始10.8MB zip及校验hash，提取只读README与目录清单；快照无git历史但作者声明为提交期导出。未验证全部源码和checkpoint、未运行实验。。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/TubularLaplace-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/TubularLaplace/精读|完整精读与原文]]
