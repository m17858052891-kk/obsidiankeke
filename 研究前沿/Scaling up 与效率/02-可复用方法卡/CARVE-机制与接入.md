---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01288"
module_id: "carve-method"
local_validation: "未运行"
---

# CARVE：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/CARVE/精读|CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling]]（v1）。用实体图与查询选少量chunk-pair重算，剩余V按相对前缀长度缩放；重排chunks和流水线减少FFN/传输开销。

## 输入、输出与采用边界

- 输入：查询、同一检索top10文本块、离线独立prefill KV与实体—块图。。
- 输出：修复部分跨块交互并重定位的请求KV，供原生decode生成回答。。
- 耦合依赖：spaCy实体抽取、IDF相似/检索分数、块KV在pinnedCPU缓存、可选块重排、preRoPE key存储、vLLM0.8.5定制prefill/xFormers。知识库更新时需更新KV和实体图。
- 接入位置：RAG 文档块 KV 复用后的跨块信息修复

## 计算与训练机制

先由query实体覆盖与检索分数激活一个chunk，再以共享实体传播和候选相关性选预算内两条pair。因果顺序较晚者整块重算，允许看自身和选中的源块；query照常读全部修复/复用KV。非pair端点的V按rho=当前块长度/截至当前前缀总长度衰减，低激活置信时回退到1，K不缩放。

重排使多条pair共享同一target，减少target FFN重算；keys离线存preRoPE，在线按最终位置旋转。分层CPU→GPU传输和CPU准备并行于GPU执行。实体选择、V缩放、内容重排和调度是不同作用，不能把全收益都称跨块Attention修复。

## 效果证据和最小采用

§6：5模型×3集，每集200query，相同检索候选与runtime；比CacheBlend .10重算平均F1+4.1，比.15 +2.8且TTFT减2.9–66.2%。图16 Hotpot/Mistral F1从38.11→pair40.35→Vscale45.24→conf48.47，最大单步来自缩放。TTFT累计1.085→.760s；72B完整prefill143.67s对15.26s含显著排队。

定位：§§3–6；图11–16；附录B–E。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备‘有限重算修复复用表征’机制。首验同候选、同cache、同总重算token比随机pair、实体pair、token偏差选择，再独立开关V缩放/重排；测回答质量及真实TTFT/P99。若收益由缩放或排队批量独占，应按对应机制记账，不能归为选择器更强。

代码入口核验：全文给出约5.5K行原型和vLLM改动细节；未运行或核仓库提交。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/CARVE-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/CARVE/精读|完整精读与原文]]
