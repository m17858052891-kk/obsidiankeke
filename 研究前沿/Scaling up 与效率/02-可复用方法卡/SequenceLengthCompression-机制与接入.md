---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.02368"
module_id: "sequencelengthcompression-method"
local_validation: "未运行"
---

# SequenceLengthCompression：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/SequenceLengthCompression/精读|Shorter Sequences, Faster Models: Sequence Length Compression as a Stackable Primitive for LLM Training and Inference]]（v1）。RMSNorm—拼接—线性投影把X个相邻token变一super-embedding；用X种块填充状态并行训练完整自回归监督。

## 输入、输出与采用边界

- 输入：原始token序列、固定压缩因子X以及不出现于真实文本的placeholder embedding。。
- 输出：长度约T/X的trunk状态与逐原始token预测；decode未满块重算并覆盖同一KV位置。。
- 耦合依赖：从头训练的compressor及trunk；训练需FA2 LSE反传和共享KV广播修改，推断只改输入分块/缓存位置bookkeeping；非预训练模型直接插即用。
- 接入位置：从头训练的序列长度压缩与因果解码

## 计算与训练机制

每块归一化后concat到Xh，线性投回h再归一化。投影初始化各槽为I/√X，随后学习槽位差别。decode当前块placeholder补满，新增token覆盖当前压缩KV，满块才推进位置。

训练构造1个完整块序列和X−1个部分块序列。部分query只读前面完整块KV，遮掉当前完整块的diagonal以免未来泄露，再加当前部分块自身KV并以LSE精确合并。X条T/X序列使attention训练O(T²/X)，FFN仍O(T)；prefill才有attention约X²节省。

## 效果证据和最小采用

表2 537M下X2 Wiki .871对control.868、Lambada40.9%对41.1%、NIAH45.4对45.2；X8为.922/29.1%/32.0%，有明显损失。图4所称7B1M prefill44.6倍来自随机权重测时，不是已验证大模型质量；真实质量仅79/234/537M、≤8K上下文。

定位：§§3–6；表1–2；图3–7；附录E/F/G/H。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备其可检验的训练—推断一致分块机制。首验X1控制、X2与等KV字节GQA保持同token/算力预算，检验精确字段、多值召回及块边界敏感；若平均分持平却稀有单证据损失，则不以吞吐抵消关键错误。

代码入口核验：全文训练构造与推断bookkeeping明确；未运行训练或kernel。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/SequenceLengthCompression-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/SequenceLengthCompression/精读|完整精读与原文]]
