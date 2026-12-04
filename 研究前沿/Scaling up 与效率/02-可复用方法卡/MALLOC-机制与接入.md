---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2601.20234"
local_validation: "未运行"
---

# MALLOC：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/MALLOC/精读|MALLOC: Benchmarking the Memory-aware Long Sequence Compression for Large Sequential Recommendation]]（v2）。把长序列缓存按序列、token、head、精度和架构分层比较；主要复用同任务下效果/计算/KV三维评估协议，排名结论因泄漏疑点与成本口径保留。

## 输入、输出与采用边界

- 输入：同一因果可见行为流、固定骨干与训练预算、缓存压缩方案、真实请求/用户活跃度分布。。
- 输出：效果–计算–KV容量的Pareto对照表，另测实际端到端延迟与更新/冷启动成本。。
- 耦合依赖：先排除标签拼接/跨时间压缩泄漏；明确每用户/每请求/批次内存分母；一致硬件与更新过程；源码若不可核不宣称复现通过
- 接入位置：潜在迁移：行为序列编码服务的缓存设计与容量评估，具体缓存更新机制和业务负载待确认。

## 计算与训练机制

作者将缓存设计分成五层：序列投影/局部注意力；token合并或淘汰；MQA/GQA/MLA等head共享或低秩KV；低比特精度；RWKV等架构替换。五类不是都能即插即用：head/架构改动通常需要重新训练，而部分淘汰、量化可以施加于训练好的模型。

统一输入/骨干后，报告AUC、用户GAUC、logloss，以及MACs和KV占用，绘制效果–资源Pareto前沿。可复用模块是一套**受控选择协议**，不是名为MALLOC的新压缩层。候选方案必须接受同样数据时点、缓存更新和错误预算约束。

## 效果证据和最小采用

Tables2–3 KuaiVideo Native/MLA AUC均.776、GAUC均.691，MACs4.36G→276.25M、KV127.88→15.98MB；H2O AUC .669。§4.3明确Linformer高分可能来自label-concatenation未来泄漏。§4.2排除embedding与非线性算子成本，报batch8请求KV，无线上AB/P99。

定位：§3.2–3.5；§4.1–4.3；Tables2–3；§4.6/4.7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：保留为评估协议与头级压缩候选；先复核标签拼接与因果mask，再同输入比较Native/GQA/MLA。原文自己提示Linformer可能未来泄漏，且MACs和KV不是实测端到端延迟，故不直接接受其方法总排名。

代码入口核验：论文给出 https://anonymous.4open.science/r/MALLOC ；web打开返回空正文（0行），未核到仓库文件；论文原文完整可读。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/MALLOC-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/MALLOC/精读|完整精读与原文]]
