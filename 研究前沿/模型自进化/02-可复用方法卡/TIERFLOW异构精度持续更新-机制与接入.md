---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.00510"
module_id: "module:TIERFLOW异构精度持续更新:mechanism"
local_validation: "未运行"
---

# TIERFLOW异构精度持续更新：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/TIERFLOW异构精度持续更新/精读|Self-Improving AI Agents on Heterogeneous Edge-Cloud Hardware: Fundamentals, Framework, and Case Study]]（v1）。在训练侧复刻各端真正执行的低bit策略，并把更新分成adapter快通道和冻结量化网格的code-flip慢通道。

## 输入、输出与采用边界

- 输入：多tier低bit权重/版本、行动轨迹与logprob、链路延迟、策略散度。
- 输出：按tier加权更新、adapter包、稀疏code补丁和交付计划。
- 耦合依赖：可解码精确边缘格式；旁路权重buffer；可比较logprob；恢复机制
- 接入位置：持续训练的训练—服务数值一致性与异构模型发布

## 计算与训练机制

在训练侧复刻各端真正执行的低bit策略，并把更新分成adapter快通道和冻结量化网格的code-flip慢通道。

## 机制

每类tier保留同量化codes/grid/adapter版本的twin，以真实行为策略计算重要性比率并分离版本差与小engine residual；rank16 adapter训练。按策略散度headroom提前传adapter，在turn边界换；merge固定grid仅发送跨舍入边界codes及位置，必要时才重拟合grid。watchdog比对engine/twin logprob检测格式故障。



## 接口

输入：多tier低bit权重/版本、行动轨迹与logprob、链路延迟、策略散度

输出：按tier加权更新、adapter包、稀疏code补丁和交付计划

依赖：可解码精确边缘格式；旁路权重buffer；可比较logprob；恢复机制

## 证据与边界

2 Orin+1 Thor、MI300X learner、50Mbps/40ms，3种子同4h：平均成功61.7%，比hot-swap高5.6pp，配对bootstrap95%CI3.2–7.9。下行比hot-swap少22倍；含经验上传总51MB/step vs326MB，不能混称22倍总流量。无twin两种子−4.9pp、无冻结grid−1.9pp且流量11倍；固定更频繁更新仍+7.3pp，时机主要省流量、twin/grid主要保效果。

只有3tier单模型和模拟App任务；恶劣链路仅1种子。每tier twin占2.6–2.8GB，随tier数增长。full-requant基线4h仅6步且报告step0，巨大差距含更新频率瓶颈；不能全部归因学习算法。量化引擎语义和残差必须实测一致。

[[研究前沿/模型自进化/01-论文原文与精读/TIERFLOW异构精度持续更新/精读|全文精读]]

## 效果证据和最小采用

2 Orin+1 Thor、MI300X learner、50Mbps/40ms，3种子同4h：平均成功61.7%，比hot-swap高5.6pp，配对bootstrap95%CI3.2–7.9。下行比hot-swap少22倍；含经验上传总51MB/step vs326MB，不能混称22倍总流量。无twin两种子−4.9pp、无冻结grid−1.9pp且流量11倍；固定更频繁更新仍+7.3pp，时机主要省流量、twin/grid主要保效果。

定位：§III及§IV案例与消融。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：未运行：同墙钟和同有效训练步分别比较BF16行为重算/twin、全requant/frozengrid、固定/散度交付；总上传下载、设备停顿和效果都计入。若twin仍不匹配真实engine或scatter补丁损坏输出则停止更新。

代码入口核验：原型与设备实验作者报告；公开实现未核验，未运行。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/TIERFLOW异构精度持续更新-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/TIERFLOW异构精度持续更新/精读|完整精读与原文]]
