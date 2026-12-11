---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.02602"
module_id: "module:ColPiPNN:mechanism"
local_validation: "未运行"
---

# ColPiPNN：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/ColPiPNN/精读|ColPiPNN: Lifting Partition-Based Graph Construction for Scalable Multi-Vector Retrieval]]（v1）。用token局部匹配投票构建文档近邻图，再按粗过滤、1bit导航和全token重排分配计算。

## 输入、输出与采用边界

- 输入：多向量文档/query、Chamfer相似度、CPU AMX/int8与量化码。
- 输出：近似Chamfer近邻图和按召回预算的top-k。
- 耦合依赖：大型AMX服务器、可离线建索引；最终重排码占主要内存；非精确检索
- 接入位置：多兴趣/多向量推荐召回与序列表示的检索扩容，潜在迁移，业务落点待确认。

## 计算与训练机制

token随机ball carving顶层fanout2，叶内相似度聚合成每token topκ文档。lift分数Σobserved(v−τ+γ)以覆盖投票近似Chamfer，选C=64后全token评分与RobustPrune/反向边。导航对文档token聚合后1bit Hamming近似，query8/document16概念粗过滤仅决定是否计算，最终50–300候选RSQ8或TQ4全token重排。

采用边界：两路44核Xeon、1.4TB RAM，不能解释为普通CPU廉价部署；召回为精确Chamfer top10一致率而非用户相关性。长图像文档1bit失效，改RSQ8；许多baseline超时后更大集直接标OOT，不能当逐一跑过。

## 效果证据和最小采用

【12数据系统对照】先强化8baseline，统一int8核后对MV-Vamana+建图几何均值快10.8倍；整体比最快竞争者建图2.2倍。MSMARCOv2 7.95B token建18.6min，90%精确近邻召回7500QPS为88核、单线程7.3ms，索引672GB。lift纯impute少4–8pp候选召回；1bit导航+精排贡献6.4–9.3倍，粗滤再1.1–1.5倍。

定位：§3式1、算法2；§4式2/3、算法3；§5表1–4及图4–9。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定embedding和精确相似度，独立比较图构建与导航优化；沿召回–延迟–内存曲线评估，分长短序列。保留同核优化baseline和全链query准备成本；若更小向量检索已达指标或尾延迟/内存不可接受则不采用。数据预算待确认，未运行。

代码入口核验：原文承诺后续开放实现/benchmark，当前仅发现fast-plaid基线链接，不当作作者已发布代码。 原文代码线索：https://github.com/lightonai/fast-plaid。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/ColPiPNN-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/ColPiPNN/精读|完整精读与原文]]
