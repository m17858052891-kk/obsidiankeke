---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01902"
module_id: "pickpack-method"
local_validation: "未运行"
---

# PickPack：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/PickPack/精读|PickPack: Scaling Context Extension To Millions Of Tokens With Sparse Attention]]（v1）。Pack把相对位置映回训练窗，Pick在FlashAttention tile循环中依据已算logit跳过低分tile，再可叠LogN锐化。

## 输入、输出与采用边界

- 输入：超出原生窗的Q/K/V、位置映射recipe、local窗口、按任务长度校准的稀疏阈值。。
- 输出：在保留key并集上重新归一化的attention输出及生成结果。。
- 耦合依赖：Hopper BLASST kernel、JetLong/DCA/三段位置recipe、阈值λ与LogN强耦合；局部和远端分别LSE后精确合并。
- 接入位置：超训练长度注意力的位置适配与在线跳块

## 计算与训练机制

Pack只保证映射后的query-key位移在[0,W−1]，不保证模型激活分布仍在训练分布。Pick先算当前tile的QK，若所有row的tile最大值都远低于已保留tile的running max则跳过exp和PV；仍须扫描所有key算QK，绝非只算固定k个key。两路LSE融合只对已保留集合精确，丢弃项仍近似。

LogN把query放大max(1,log位置/logW)，使长窗更尖锐，也改变同λ下的稀疏率。DCA原温度被替换而非叠加；必须把位置、稀疏、温度三项独立对照。

## 效果证据和最小采用

表1 Qwen3-8B128K JetLong RULER70.00→加Pick72.05→再LogN78.88，不能把8.88全归稀疏；DCA加Pick为64.47→64.43。表4 Qwen3.5-9B4M QAMPARI50query覆盖22.4→34.0，1.22倍；表8同8K输出整请求128K1.07倍、1M1.22倍。

定位：§§3–5；表1–9；附录A校准与C样本量。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备位置压缩×注意力稀疏×温度的组合分解。首验固定映射与温度扫稀疏，再固定稀疏扫温度，并在独立开发集锁阈值；比较长距/多证据召回、任务误差与端到端延时。若收益主要由LogN或评测集调稀疏带来，限制归因。

代码入口核验：全文给出BLASST内融合规则及精确recipe；未运行复现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/PickPack-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/PickPack/精读|完整精读与原文]]
