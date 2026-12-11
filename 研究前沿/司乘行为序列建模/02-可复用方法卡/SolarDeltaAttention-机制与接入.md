---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.08728"
module_id: "module:SolarDeltaAttention:mechanism"
local_validation: "未运行"
---

# SolarDeltaAttention：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/SolarDeltaAttention/精读|Solar Delta Attention: Channel-Grouped Decay Gates for Chunkwise Delta-Rule Linear Attention]]（v1）。把线性注意力逐通道衰减改为16通道共享门控，在保留多时间尺度的同时匹配矩阵乘硬件。

## 输入、输出与采用边界

- 输入：序列Q/K/V、delta写入强度、分组衰减门。
- 输出：固定大小序列状态与注意力输出。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：司乘长行为序列的线性状态记忆与训练吞吐迭代。

## 计算与训练机制

状态 S_t=(I-beta_t k_t k_t^T)Diag(E exp(g_t))S_{t-1}+beta_t k_t v_t^T；E把G个门控广播到键通道。G=1对应按头门控，G=d_k对应逐通道。主配置d_k=128/G=8，每组16通道先GEMM再施加组内共享衰减并求和，避免先把可能溢出的指数折进输入；FlashSDA配合Blackwell chunk64与FP32门控梯度求和。

采用边界：核函数针对B200/特定维度，不能承诺其他硬件同加速；35B单种子。需训练匹配门控，不是任意预训练模型无损替换。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

1.3B三种子SDA G8训练loss2.0545 vsKDA2.0533（+0.06%），G1为+0.36%；WikiText15.57 vs15.60。35B单种子8K训练总墙时减少24.3%，kernel前反向约3倍，论文明确未分离结构与实现优化对全部加速的贡献。

定位：§2–4更新式/硬件实现；§5表2与墙时。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定模型参数、样本与训练预算比较按头/分组/逐通道门控；同时量总训练时长、长间隔行为召回与AUC/校准，若仅核函数更快或长程信号退化则不采用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/UpstageAI/FlashSDA)：已核FlashSDA，当前面向SM100训练/prefill；未提供解码kernel，不泛化到所有硬件/解码路径。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/SolarDeltaAttention-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/SolarDeltaAttention/精读|完整精读与原文]]
