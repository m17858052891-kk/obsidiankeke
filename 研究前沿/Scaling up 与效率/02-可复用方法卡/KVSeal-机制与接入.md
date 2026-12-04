---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2611.40469"
module_id: "kvseal-method"
local_validation: "未运行"
---

# KVSeal：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/KVSeal/精读|KVSeal: Serving Long-Context LLMs with Losslessly Compressed KV Caches]]（v1）。每head-page将BF16指数编码成4bit窗口加异常原值，融合解压attention并维护raw/compressed双池。

## 输入、输出与采用边界

- 输入：已填满的BF16 KV页、离线每层每head指数窗口、异常容量和raw保留池。。
- 输出：可逐位恢复原KV的压缩页及attention输出；压缩格式无损不保证完整输出token相同。。
- 耦合依赖：每16token封页、4bit exponent+8bit sign/mantissa、异常位置/原bits记录、page状态与引用生命周期；vLLMpaged分配和定制kernel。
- 接入位置：BF16 KV 无损压缩与混合页运行时

## 计算与训练机制

16个连续指数编码4bit，窗口外值用4byte记录保存位置及原始BF16；常规sign/mantissa全保留。固定slot异常容量溢出则整K/Vhead-page保raw，绝不截断异常。OPEN→SEALED→COMPRESSED或RAW，发布压缩页后释放raw副本。

decode边读边恢复，raw与compressed独立attention后用LSE归并；页面逻辑位置不改。该归并数学等价但浮点归约顺序与原FA2不同，解释KV无损而文本可能不同。长prefill重解压开销高时改一次materialize+FA2，需额外BF16workspace。

## 效果证据和最小采用

§5表1：物理含escape预留压缩1.306倍，非4bit总体4倍；表2 Llama六任务49.72→49.51、Mistral50.05→49.96，完整token序列仅70.1%/81.1%一致。96K端到端decode1.13–1.19倍，容量+24–26.4%；5%异常率kernel .85倍反慢。

定位：§§3–6；表1–3；图8–13。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备位精确表示压缩的工程取舍。首验先逐位KV恢复与异常溢出fallback，再固定kernel归约比较输出差，最后同GPU总字节比吞吐/容量；若压缩省字节但解码指令或CPU封页元数据令P99变差，不以kernel均值验收。

代码入口核验：全文页格式、异常恢复和状态机可核；未运行代码或集成复现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/KVSeal-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/KVSeal/精读|完整精读与原文]]
