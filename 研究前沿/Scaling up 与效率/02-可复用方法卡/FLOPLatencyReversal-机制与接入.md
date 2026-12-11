---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.08656"
module_id: "module:FLOPLatencyReversal:mechanism"
local_validation: "未运行"
---

# FLOPLatencyReversal：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/FLOPLatencyReversal/精读|When FLOP-based Latency Rankings Reverse Across Accelerator Generations]]（v1）。低 FLOPs 结构在换硬件后可能更慢；用计算量与访存量共同检查交叉点。

## 输入、输出与采用边界

- 输入：两候选计算图、目标硬件及输入形状。
- 输出：跨硬件延迟排序与交叉点。
- 耦合依赖：依赖真实算子融合、缓存与内存行为；理论字节估算需以实测校准。
- 接入位置：排序或序列模型的低秩、瓶颈及部署加速。

## 计算与训练机制

用 t≈max(F/P,Q/B) 比较两个算子。若 Fa<Fb 而 Qa>Qb，机器计算/带宽比越过 Fb/Qa 可反转排序；再对真实形状测量验证。

采用边界：作者故意阻断融合并复制批内权重，构造不等于实际服务；两结构不保证同质量。小尺寸存在固定开销反例；没有证明 P99 改善。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

受控 BF16 实验：M=4096，低秩/稠密延迟比在 TPU v5p 为0.82、v6e为1.05；Roofline 在55个配置中判断对49个。

定位：方法交叉点推导、表2及配置扫描。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定输入形状、精度与质量门槛，对原结构和瓶颈同时测 FLOPs、读写字节、吞吐和延迟；只降 FLOPs 不降实测延迟判失败。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；引用基线仓库不等于作者已开源，未执行作者代码。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/FLOPLatencyReversal-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/FLOPLatencyReversal/精读|完整精读与原文]]
