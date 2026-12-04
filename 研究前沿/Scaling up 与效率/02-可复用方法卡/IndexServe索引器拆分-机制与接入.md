---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2611.41127"
module_id: "module:IndexServe索引器拆分:mechanism"
local_validation: "未运行"
---

# IndexServe索引器拆分：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/IndexServe索引器拆分/精读|IndexServe: Disaggregating the Indexer as a Service for Efficient Sparse-Attention LLM Serving]]（v1）。把长上下文稀疏注意力的索引与scan/select移到独立加速器，核心价值是释放decoder显存增batch；通信与图重放是必要条件。

## 输入、输出与采用边界

- 输入：每层query、新indexkey、评分系数、长上下文索引与session句柄。
- 输出：原评分规则top-k token IDs及更大decode batch。
- 耦合依赖：高速设备互联；图重放设备同步；分页索引；完整KV可hostoffload
- 接入位置：稀疏大模型推理的状态拆分与显存/通信/吞吐权衡

## 计算与训练机制

把长上下文稀疏注意力的索引与scan/select移到独立加速器，核心价值是释放decoder显存增batch；通信与图重放是必要条件。

## 机制

decoder保留权重、投影、稀疏attention与host完整KV；专用indexer持有索引键，接收query/newkey/系数并返回top-k IDs。设备侧通信和固定buffer图重放避免逐层host发起开销，PagedIndex按需增长，按长度/profile做调度，留长任务服务机会。



## 接口

输入：每层query、新indexkey、评分系数、长上下文索引与session句柄

输出：原评分规则top-k token IDs及更大decode batch

依赖：高速设备互联；图重放设备同步；分页索引；完整KV可hostoffload

## 证据与边界

Ascend A3、DeepSeekV3.2 INT8/GLM5.1 INT4，40–140K上下文，仅decode预载KV，吞吐按16/(16+已用serviceNPU)归一化。各自峰值比ECHO高3.82–8.32倍/2.46–2.88倍，但峰值处不同负载与延迟；严格80ms平均ITL收益有限，峰值约149ms。仅搬索引45.2tok/s低于基线62.4；依次加图重放/设备通信/PagedIndex/调度到109.9/207.5/299.2/346.1。greedy下一token一致100%。

未计prefill/初次索引传输；资源归一化排除专用服务器闲置NPU。短SLO可能被远程路径反噬；扩decoder到indexer容量后吞吐下降4.7%。证明两模型数值一致不能推出任意算子等价，专用互联和后端依赖强。

[[研究前沿/Scaling up 与效率/01-论文原文与精读/IndexServe索引器拆分/精读|全文精读]]

## 效果证据和最小采用

Ascend A3、DeepSeekV3.2 INT8/GLM5.1 INT4，40–140K上下文，仅decode预载KV，吞吐按16/(16+已用serviceNPU)归一化。各自峰值比ECHO高3.82–8.32倍/2.46–2.88倍，但峰值处不同负载与延迟；严格80ms平均ITL收益有限，峰值约149ms。仅搬索引45.2tok/s低于基线62.4；依次加图重放/设备通信/PagedIndex/调度到109.9/207.5/299.2/346.1。greedy下一token一致100%。

定位：§4–5与消融图6，资源计量和Scope段。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：未运行：同总设备数和同ITL/P99预算比较共置/仅远程/完整机制，计prefill与冷启动、闲置设备成本；同时校验token IDs和输出。若峰值收益在相同SLO或完整成本下消失，不按摘要倍数决策。

代码入口核验：含Ascend后端原型及ECHO重实现；公开可复现状态未核、未运行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/IndexServe索引器拆分-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/IndexServe索引器拆分/精读|完整精读与原文]]
