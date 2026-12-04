---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.02036"
module_id: "sealkv-method"
local_validation: "未运行"
---

# SealKV：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/SealKV/精读|SealKV: Accurate Low-Bit KV Compression for Faster LLM Inference]]（v1）。BF16保护sink/recent，中段块均值消除后做Hadamard与trellis量化，解码attention内融合重建，不回写解量化KV。

## 输入、输出与采用边界

- 输入：各层各head的K/V、完整待封存块、当前query及配置的位宽/窗口。。
- 输出：封存KV码、token尺度和块均值，以及直接从压缩KV求得的attention/logits。。
- 耦合依赖：固定RHT、CPTC或QTIP trellis码本、Viterbi封存、块均值元数据；H100/H200融合kernel及vLLM，BF16sink128/window256须计全缓存容量。
- 接入位置：长上下文有损 KV 压缩的精度与吞吐权衡

## 计算与训练机制

同一块完成后在recent窗口内等待固定距离，再一次封存，避免每步重编全历史。旋转在RoPE后做，K/V/Q共基，attention输出乘逆旋转。块均值用存储后的均值而非理想均值作残差，量化误差被纳入残差；每token按标准差缩放后trellis编码。

融合kernel把重建式直接代入QK与PV：key均值只每块算一次，value均值按该块attention质量补一次rank1项。码本查表留寄存器，避免解量化全缓存内存往返。2/3/4 bit是payload，必须加token尺度、均值、padding和BF16边界才是实际bits/value。

## 效果证据和最小采用

§4表2–6：Qwen三尺寸K4V2为3.41bits/value，六任务均值距BF16≤.7；2.41bits的K2V2分别损失3.81/2.35/.37点。64K五任务BF1686.5、K4V4 85.9。GPT-OSS多种quantizer加BMS均改善，但多加.25bit。§4.7/附录C.1：batch1 kernel仅.68倍，prefill TTFT为BF16的1.24–1.27倍。

定位：§§2–4、6；表2–6；附录A表9–11、C表14–18、E/H。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备可迁移的块均值处理与成本拆分。首验相同有效bits、相同sink/window比标量量化±BMS和trellis±BMS，同时报告任务误差、KL、完整KV总字节、TTFT和TPOT；若收益仅来自额外高精度区/更大batch，不归给码本。

代码入口核验：全文给出算法、服务集成与附录配置；未运行复现，未独立核作者仓库版本。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/SealKV-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/SealKV/精读|完整精读与原文]]
