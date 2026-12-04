---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2610.21336"
module_id: "module:HeadSparseRL-按梯度选头与跨任务分配:mechanism"
local_validation: "未运行"
---

# HeadSparseRL-按梯度选头与跨任务分配：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/HeadSparseRL-按梯度选头与跨任务分配/精读|Ranking and Partitioning of Attention Heads for Sparse and Continual Reinforcement Learning Fine-tuning]]（v2）。用初始头梯度范数排序，再以互斥或部分共享头分配控制连续任务干扰；保留参数分配和实际优化器冻结机制，理论仅局部条件保证。

## 输入、输出与采用边界

- 输入：冻结基座、任务训练批的逐头梯度重要性、可训练注意力头预算与旧任务头分配。
- 输出：Top-k头掩码及跨任务不同头集的策略更新。
- 耦合依赖：必须检查分布式梯度聚合、优化器后权重恢复与独立评测数据；仅梯度mask不足以阻断weight decay；Top-k不在所有规模胜随机
- 接入位置：序列模型或策略模型持续更新时，能否只改任务有效且少伤旧任务的注意力头

## 计算与训练机制

以头为不重叠参数块，计算任务初始梯度g_h的L2范数，固定预算选Top-k。欧氏梯度流瞬时下降率等于所选梯度范数平方，因此Top-k在t=0最优；有限时段解释额外要求沿路径方向曲率有界，不是初始排名永远有效。

连续任务A→B时，旧任务loss变化导数绝对值≤||g_A,S||·||g_B,S||，而B下降率为||g_B,S||²。可优先选择B梯度大、A梯度小的头；作者示范Top–Bottom、轮流选未分配头以及3任务25%各自+25%共享。分区并不隔离前向激活，所以不保证完全无遗忘。

Adam部分以组lasso阈值解释一阶moment范数对支持集的选择；这不等于任何固定k的真实Adam损失下降都严格按原梯度最优。需要原文的预条件/曲率假设及实证近似。

用初始头梯度范数排序，再以互斥或部分共享头分配控制连续任务干扰；保留参数分配和实际优化器冻结机制，理论仅局部条件保证。

最小采用：固定序列骨干、训练数据和可更新参数预算，比较头梯度Top/随机/Bottom、同层配额，以及旧头复用/互补分区；同时评价新旧时间窗并核查Adam后冻结参数确实不动。

代码核验：已核github.com/srzer/head-sparse-rl提交16db49e78bd681dcd9e0969a31d9b0ddc13d0f78；miles/utils/head_grad_importance.py及megatron_utils/head_sparse.py含梯度mask与优化后恢复，入口examples/head_sparse/rank_qwen3_4b.sh/train_qwen3_4b.sh；未运行。论文数值来自作者材料，不是本地复现结果。

## 效果证据和最小采用

v2 Table1：Qwen4B Math Top50%56.9±2.8对Bottom50%50.8±2.5，但Full58.2；Qwen1.7B Math随机38.6胜Top36.7。Tables17–18同检查点分区保旧75.2对复用67.6，但新任务37.7对38.4，显示稳定塑性代价。

定位：v2 §3–6、Tables1–3/17–19与AppendixC，关键理论条件与稳定塑性对照；作者实现入口和冻结机制只读核验，未训练。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定序列骨干、训练数据和可更新参数预算，比较头梯度Top/随机/Bottom、同层配额，以及旧头复用/互补分区；同时评价新旧时间窗并核查Adam后冻结参数确实不动。

代码入口核验：已核github.com/srzer/head-sparse-rl提交16db49e78bd681dcd9e0969a31d9b0ddc13d0f78；miles/utils/head_grad_importance.py及megatron_utils/head_sparse.py含梯度mask与优化后恢复，入口examples/head_sparse/rank_qwen3_4b.sh/train_qwen3_4b.sh；未运行。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/HeadSparseRL-按梯度选头与跨任务分配-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/HeadSparseRL-按梯度选头与跨任务分配/精读|完整精读与原文]]
