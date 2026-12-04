---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01782"
module_id: "alignkv-method"
local_validation: "未运行"
---

# AlignKV：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/AlignKV/精读|AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection]]（v1）。用FullKV未来注意力和span标签训练轻量block scorer，在固定层级总预算下保护anchor并整块选KV。

## 输入、输出与采用边界

- 输入：prefill可观察的近期attention、位置、prompt NLL、随机key投影和局部统计31通道；未来token与答案仅离线监督。。
- 输出：每层每KVhead选定prompt位置集合，满足层内总cardinality；生成追加KV另计且会增长。。
- 耦合依赖：75,778参数conv scorer、q8 blocks、4sink+8recent anchors、model-specific训练；NLL原版需第二次prefill，singlepass要暂留完整KV。
- 接入位置：固定预算下可学习的提示 KV 保留策略

## 计算与训练机制

teacher forcing或完整模型续写给未来被使用概率，等价多答案作group平衡；块KL/BCE/span-margin监督与实际按块选择一致。head预算按最近query的topB注意力质量分配，截断后余数修正保证层总slot。先选整块再按token补余，anchor保护不保证中段任意span必留。

论文补充分析显示NLL学习对高熵UUID很强，future-attention标签更利广义RULER；相同输入的token-loss训练未稳定弱于block-loss。因此核心是完整评分堆栈，不能单独归因未来蒸馏或块损失。

## 效果证据和最小采用

表1–3：Llama Flag B512恢复116/128，matched heuristic19/128、Full122；RULER84.89对R-KV76.03，但去UUID后87.10对85.80。LongBench47.70低于Full49.11且与压缩基线无差；MathHay40/602对Snap42、Full189。Qwen重训RULER72.33低于R-KV73.60。

定位：§§3–4；表1–5；§4.2匹配重训/§4.3多步/§4.4服务。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备‘平均质量不能代表精确证据完整’这一验证路线。首验同保留字节比启发式、NLL-only、future-only及组合，单列稀有实体/精确字段全span恢复与多步预测；若只提高UUID而实际决策/长链无收益，保留专用缓存用途。

代码入口核验：全文披露多版本score训练与单pass服务；未执行复现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/AlignKV-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/AlignKV/精读|完整精读与原文]]
