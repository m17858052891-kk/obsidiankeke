---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01233"
module_id: "attnex-method"
local_validation: "未运行"
---

# AttnEx：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/AttnEx/精读|AttnEx: Sparse-Attention Indexing with Per-Layer Head Allocation and Streaming Top-k]]（v1）。校准每层indexer head数，以coverage损失预算分配；streaming exact top-k与融合评分减内存流量。

## 输入、输出与采用边界

- 输入：冻结DSA/MLA模型的query/hidden states、原FP8 key cache、离线coverage曲线与允许损失预算。。
- 输出：各层可变head indexer的top2048 key索引；top-k对新计算分数精确，不保证和原indexer相同。。
- 耦合依赖：每模型23文档、约8 H100小时校准，Q投影和head权重重训；Hopper CUDA/DeepGEMM定制，vLLM/SGLang plugin，原key投影/cache不改。
- 接入位置：稀疏注意力索引器的分层计算预算与精确 top-k kernel

## 计算与训练机制

为每层2/4/8/16/32head训练候选，冻结key投影与模型；按heldout coverage曲线边际收益分配head，达到总损失B。单层覆盖丢失给attention输出norm上界，但总层损失相加不等于端到端误差界。

流式top-k用已经看到的至少k个score给最终第k名下界，低于阈值bin者安全丢弃；只保留候选到片上buffer，overflow回退exact重扫。短输入保DeepGEMM评分再单次读score；长输入融合评分过滤，避免Nquery×Nkey矩阵落HBM。decode仍按32head padding，故不主打解码提速。

## 效果证据和最小采用

§5：DeepSeekV3.2平均head64→15.6、GLM5.1 32→15.2；128K八任务无可检出质量差，MC p≥.25。8H200 native TTFT最高1.52/1.25倍；1M默认512MB预算1.76/1.28倍，TPOT仍±5%。55配置top-k数值校验通过；1M若给GLM原indexer8GB工作区可比fused快5%但容量更小。

定位：§§3–5；式2/3、算法1；图6–14；表3–5。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备复杂工业模型的indexer预算分配与exact筛选工程。首验同top-k/同score，先仅换streamingkernel确认索引完全一致，再加入分层head重训；对照uniform相同head总数，报告质量与TTFT、workspace/KV容量，若仅增workspace就更快则按内存SLO取舍。

代码入口核验：原文披露约950行plugin和1800行CUDA/C++、FP32校验；未执行代码。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/AttnEx-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/AttnEx/精读|完整精读与原文]]
