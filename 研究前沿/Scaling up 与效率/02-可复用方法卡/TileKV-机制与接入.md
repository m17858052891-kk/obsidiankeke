---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.12029"
module_id: "module:TileKV:mechanism"
local_validation: "未运行"
---

# TileKV：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/TileKV/精读|Rearchitecting the KV Cache for On-CPU LLM Serving]]（v1）。CPU前缀缓存按读取时间而非只按占用调度，联合缓存格式、attention核与SLO。

## 输入、输出与采用边界

- 输入：缓存请求、硬件读取成本、SLO。
- 输出：KV布局和读时驱动批次。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：序列大模型推理缓存与批调度的工程储备。

## 计算与训练机制

同请求多个查询/头共享每次前缀读；KV以AMX可直接乘的INT8布局落盘内存，减少逐次转型；按CPU/模型校准的读时成本安排prefill与decode，兼顾TTFT和TPOT。

采用边界：依赖Intel AMX和自定义核；调度、共享读、INT8组合效应，不是单一量化效果；缓存工作集对比未配SSD层；非推荐排序直接收益。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

同硬件同缓存容量对比，warm16K默认SLO goodput4.12×，宽松2倍SLO为2.47×；聊天仅1.05–1.11×。摘要up to48.3×是特定负载上限，不用于一般预测。

定位：§3–5、表2、SLO敏感性图19。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在目标CPU用相同请求回放、模型权重、缓存容量及SLO，分开比较共享读/INT8/读时调度；测quality、goodput、P95 TTFT/TPOT；若转型或核开销抵消读量则不迁移。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/GyuyeongKim/TileKV-public)：已回读仓库标题与README确认论文对应及入口；未逐文件核验、未执行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/TileKV-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/TileKV/精读|完整精读与原文]]
