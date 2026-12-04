---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.39598"
module_id: "module:canonical-regret-crossover"
local_validation: "未运行"
---

# SharpRegret：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/SharpRegret/精读|Sharp Prediction Regret under Information Restriction: Canonical Losses and Singular Limits]]（v1）。证明规范proper损失中表示遗漏尺度与标签过渡宽度共同决定遗憾从方差阶到标准差阶的跨越。

## 输入、输出与采用边界

- 输入：保留信号、独立遗漏残差、规范link、边界密度和标签温度；谱特例需Gaussian/PSD。
- 输出：有条件的最优遗憾尺度及学生尺度校准公式。
- 耦合依赖：独立残差与一致可积；边界密度有界且正；匹配平滑规范link；人口目标与有限样本优化必须区分
- 接入位置：表示压缩与容量选择的理论诊断；真实MLP/业务迁移待验证

## 计算与训练机制

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/SharpRegret/精读|完整精读]] · [原文](https://arxiv.org/abs/2611.39598)

输入：保留信号、独立遗漏残差、规范link、边界密度和标签温度；谱特例需Gaussian/PSD。输出：有条件的最优遗憾尺度及学生尺度校准公式。

依赖：独立残差与一致可积；边界密度有界且正；匹配平滑规范link；人口目标与有限样本优化必须区分。

## 两个尺度必须一起看

教师看到$F_\varepsilon=H_\varepsilon+\varepsilon Z_\varepsilon$，学生只看到$H_\varepsilon$。教师概率$P(\tau F_\varepsilon)$，学生$P(\alpha H_\varepsilon+\beta)$；$\varepsilon$是遗漏信号标准差，$1/\tau$是标签概率由0过渡到1的宽度。这里“教师/学生”是人口风险近似问题，不是已经训练的蒸馏系统。

规范严格proper二元损失由$A'(u)=P(u)$给出：$L(q,u)=A(u)-qu$，遗憾$D_P=L-B_P(q)$。Logistic link对应log loss且潜在分布方差$v_P=\pi^2/3$；Gaussian link对应另一种规范损失，**不是probit概率加普通log loss**。Brier的规范坐标有界，不属于论文全实线link的矩恒等式类别。

## 精确积分恒等式到渐近校准

阈值变量$T$均值$\mu$、方差$v$，CDF为$Q$。命题2.3给：

$$\int_{\mathbb R}[A(bx+c)-Q(x)(bx+c)]dx
=\frac{v_P}{2b}+\frac{bv}{2}+\frac{(b\mu+c)^2}{2b}.$$

最优$b=\sqrt{v_P/v}$、$c=-b\mu$，最小$\sqrt{v_Pv}$。这依赖规范坐标及积分测度，不是任意数据集损失只由标签前两矩决定。

定理3.4的条件包括：$H_\varepsilon,Z_\varepsilon$独立，残差均值0方差1且平方一致可积；保留信号密度全局一致有界、零附近一致收敛，边界密度$\rho_0>0$；教师和学生同link，$P\in C^2$且$P'>0$。在$\varepsilon\to0,\tau\to\infty$的任意联合路径：

$$E_{\varepsilon,\tau}^{P,P}\sim
\rho_0\frac{\tau\varepsilon^2}{1+\sqrt{1+\tau^2\varepsilon^2/v_P}},\qquad
\alpha_*=(\tau^{-2}+\varepsilon^2/v_P)^{-1/2},\quad\beta_*=0.$$

当$\tau\varepsilon\to0$，代价约$\rho_0\tau\varepsilon^2/2$；当$\tau\varepsilon\to\infty$，约$\rho_0\sqrt{v_P}\varepsilon$。不能直接套普通二阶展开跨过确定标签极限；定理专门处理小差值相消后的相对误差。

## 表示缺失与解码器限制不同

§4精确区分“只观察H造成的Bayes风险差”与“只允许仿射规范解码器”的额外遗憾。总遗憾的主阶可以只依赖遗漏方差，但两部分如何分配依赖残差分布；Wasserstein表示刻画解码器限制。因此相同总误差不意味着不同表示/校准器在机制上等价。正则区间仿射解码器额外项是低阶，奇异区间未必。

## 低秩模型与证据适用范围

高斯输入、中心化半正定二次教师、PSD秩$p$学生下，谱对齐与条件仿射松弛将抽象结果推广到全局秩约束。遗漏标准差$s_p^2=2\sum_{j>p}\lambda_j^2$。若$\lambda_j=Cj^{-\gamma},\gamma>1/2$且$d/p\to\infty$，确定标签log loss近似误差阶为$p^{1/2-\gamma}$，而平方logit重构误差是$p^{1-2\gamma}$（推论5.12/备注5.13）。这是特定观察/损失模型的差异，不是“所有分类比回归难一倍”。$p$是秩/宽度，不是总参数量$dp$。

定理7.3在有限正温度、规定的Gaussian/PSD/规范损失人口目标下，因子化$S=WW^\top$没有非全局局部极小，非全局驻点有负Hessian方向。不能推成一般MLP、有限训练集或SGD可找到最优的保证。

§8是人口积分的数值说明，比较全谱系数优化、单尺度优化、闭式校准；d=4096谱实验和Fourier求积验证跨越律，未提供真实推荐数据/线上效果。论文没有通过业务实测验证“校准可补偿所有低秩损失”。

## 可复用机制

`module:canonical-regret-crossover`：把表示误差尺度、标签过渡宽度、边界密度放在同一诊断中；输出对损失量级与学生尺度的有条件预测。属于理论工具，非即插即用损失函数。优先用于可控压缩验证及反例构造，进入真实模型前需检查残差依赖、link失配和有限样本误差。



代码状态：未确认独立作者完整代码；数值方法及Fourier积分附录可读，未运行。

本地验证：未运行。

## 效果证据和最小采用

命题2.3积分恒等式；定理3.4跨越律；推论5.12幂律指数；定理7.3仅限定人口目标无伪局部极小；§8为数值积分而非业务实测。

定位：§2–8，命题2.3/定理3.4/4.4/7.3，附录B。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定Gaussian二次教师及谱，扫温度与保留秩，对比原尺度截断、闭式尺度、单尺度优化和谱系数优化；检验减教师熵后的遗憾与理论比值。满足假设仍不收敛即反证；相关残差/失配link仅作边界测试。

代码入口核验：未确认独立作者完整代码；数值方法及Fourier积分附录可读，未运行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/SharpRegret-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SharpRegret/精读|完整精读与原文]]
