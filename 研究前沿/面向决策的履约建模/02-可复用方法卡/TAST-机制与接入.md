---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "doi:10.3390/sym18091536"
module_id: "module:tast-topology-selection"
local_validation: "未运行"
---

# TAST：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/TAST/精读|TAST: Task-Aware Sparse Topology Learning for Multi-Task Recommendation]]（published-20260915）。学习任务专属连接/神经元掩码，再冻结主干做有界适配，用验证集选择是否采用细化分支。

## 输入、输出与采用边界

- 输入：共享特征、任务ID/embedding、各任务标签与独立验证集。
- 输出：带任务掩码的多任务概率及任务级细化开关。
- 耦合依赖：两阶段训练与冻结规则；独立验证和任务级开关持久化；同容量/同计算对照；当前实现为dense mask，不能预设稀疏算子收益
- 接入位置：多场景/多阶段行为目标负迁移与共享MLP容量分配；具体业务任务口径待确认

## 计算与训练机制

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/TAST/精读|完整精读]] · [原文](https://www.mdpi.com/2073-8994/18/9/1536)

输入：共享特征、任务ID/embedding、各任务标签与独立验证集。输出：带任务掩码的多任务概率及任务级细化开关。

依赖：两阶段训练与冻结规则；独立验证和任务级开关持久化；同容量/同计算对照；当前实现为dense mask，不能预设稀疏算子收益。

## 基线与结构

Shared-Bottom对所有任务使用同一条参数路径；MMoE/PLE等通过预设专家分享表示。TAST把“哪些参数共享”变成可学习对象：同一共享权重矩阵上，每个任务用不同神经元与连接mask，仍允许交集。

![[研究前沿/面向决策的履约建模/01-论文原文与精读/TAST/assets/TAST-figure2.png|原文图2：两阶段结构及验证后选分支]]

**Stage1**：任务embedding经小网络得到条件向量，低秩生成各层连接分数与神经元分数。密度控制器为任务×层分配神经元/连接密度。先top-k保留神经元，再只在输入输出神经元均有效的位置中选连接；训练用straight-through松弛，最终硬化为二值mask。

$$s_{l}^{(t)}=(W_l\odot M_l^{(t)})h_{l-1}^{(t)}+b_l,$$
$$h_l^{(t)}=D_l\left(N_l^{(t)}\odot F_l(s_l^{(t)})\right).$$

F为非末层LayerNorm+ReLU，D为非末层dropout。训练目标是任务BCE之和加密度预算：

$$L^{(1)}=\sum_t L_{{BCE},t}+\lambda_b\left[(\bar\rho_M-\rho_M^\star)^2+(\bar\rho_N-\rho_N^\star)^2\right].$$

**Stage2**：冻结embedding、共享网络、mask和任务塔第一块；在第二层pre-activation加零初始化的有界适配器修正：

$$\Delta z^{(t)}=\alpha\tanh A_t(q^{(t)};\Psi_t).$$

适配器训练，第二层/输出层以更小学习率更新。每个任务只有验证AUC增益至少ε才用修正分支；选后平均验证AUC还需超过Stage1至少δ，否则全模型退回Stage1。论文ε=10^{-4}。所有选择在测试前固定。它是一次验证选模规则，不是统计覆盖保证；反复候选尝试仍需独立最终窗口。

## 训练与对照证据

四个AliExpress国家集用同一曝光空间预测CTR/CTCVR：标签1/2为CTR正，只有2为CTCVR正，不能写成点击条件CVR。保留发布训练集，将发布测试集按固定seed42一分为二作验证/测试。UserBehavior用既有处理版四任务和既定切分；该设置不自动证明时间外泛化。

五随机种子；固定MoME作paired t-test比较并跨五数据集Holm修正。只有AliExpress-US和UserBehavior平均AUC改善通过校正（p=.0017/.0003）；NL/ES/FR没有达到显著，不能说五集都显著。

| 证据 | 结果与解释 |
| --- | --- |
| 表6，UserBehavior mean AUC | MoME .7244 → TAST .7354；主要由Stage1实现 |
| 表7，去样本修正→全部强制修正 | NL/ES仅+.0001，FR/US在报告精度下0，UB+.0002 |
| 表7，强制修正→验证选分支 | NL再+.0020、ES+.0010、FR+.0002，US/UB无可见变化 |
| 表8，NL部署参数 | TAST .647M，Shared-Bottom .641M，MoME 5.263M |
| 表8，NL批量时延 | TAST 2.82ms，Shared-Bottom 1.89ms，MoME 12.27ms |

**并非物理稀疏执行**：作者明确仍使用dense GPU算子乘mask。其结构活动容量.407M不等于实际只计算这些参数；相对MoME的77%时延下降主要来自紧凑架构和去专家路由，不能归因成“mask跳过了计算”。测量是单RTX5090D、FP32、batch32768、50次warmup+200次计时；不含在线端到端P99证据。相对Shared-Bottom反而多.93ms。

## 源码与未覆盖依赖

作者库实际有`topology.py`、`refinement.py`、`trainer.py`和数据入口；已静态核trainer的Stage2参数冻结、验证分支选择和测试读取保存开关。属于作者实现，不是第三方复刻；尚未核数据处理后标签的全部生成过程、运行依赖与每表重现，不称运行通过。共享层256/128、任务塔128/64，embedding128，batch32768；基线最多50epoch、TAST40+5epoch不等于严格等FLOPs。

## 可复用机制

模块ID：`module:tast-topology-selection`。输入同一曝光样本的字段与多个可观察标签；任务条件生成mask，输出各任务概率。Stage1可独立作模块级对照；Stage2和验证选择必须成套分析，不能用完整效果证明adapter单独有效。推理删去拓扑生成器/密度控制器和未选分支，保留固定mask。最有复用价值的是任务容量/共享路径学习，以及“额外模块不默认进入最终模型”的验证规则。



代码状态：作者GitHub tree、trainer.py和topology.py已静态核验冻结与验证开关，未运行。

本地验证：未运行。

## 效果证据和最小采用

5数据集仅US/UserBehavior显著；表7细化增量小，选择分支贡献另计；表8dense masked执行，低延迟不能归因稀疏kernel。

定位：§3–4；表3–8；作者trainer/topology。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定特征、任务标签、时间切分和计算预算，对比共享MLP、随机等密度掩码、学习掩码及匹配容量MLP，再单独加适配/验证选择；检查最差任务与概率指标。若只胜过过大MoE或独立测试无Stage2收益，就不支持额外复杂度。

代码入口核验：作者GitHub tree、trainer.py和topology.py已静态核验冻结与验证开关，未运行。。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/TAST-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/TAST/精读|完整精读与原文]]
