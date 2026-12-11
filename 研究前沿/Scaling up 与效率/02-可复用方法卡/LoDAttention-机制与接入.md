---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2612.06330"
module_id: "module:LoDAttention:mechanism"
local_validation: "未运行"
---

# LoDAttention：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/LoDAttention/精读|Level of Detail Attention: Allocating Resolution Instead of Sparsity]]（v1）。对低优先级历史保留带质量的粗摘要，高优先级区域展开精算。

## 输入、输出与采用边界

- 输入：长序列KV、查询、区域/页归属。
- 输出：粗细分辨率混合的注意力输出。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：长行为序列的检索压缩与摘要注意力，需重新适配位置编码/因果可见性。

## 计算与训练机制

按语义区域维护计数n、均值k/v，用logit=q·k̄+log n代表粗区域；选高粗质量区域展开原KV，并移除该区域摘要防重复。三层版本按页展开、余部以残差摘要保留；局部窗口精算。Jensen说明粗质量是下界，score–value协方差仍会造成输出误差。

采用边界：高质量区域不保证最优误差路由；HotpotQA等有退化。短上下文少获益，索引/页池/量化元数据有额外内存，连续批处理与内核移植仍待验证。视频仅四prompt一seed，不作为质量等价证据。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【质量/成本】RULER64K Qwen94.39对dense96.17，K2 92.04对93.06；8篇Prolong PPL差在.26%内。128K注意力耗时改善4–13倍；是从no-op基线相减估计attention时间，不等于端到端加速。

定位：§2.1–2.3、§4.1–4.4、§7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定主干和历史，比较全量、硬TopK、带log n粗细混合；同端到端P99/显存预算衡量LogLoss/NDCG与关键历史召回，检查重复计数和摘要更新。若重要稀疏事件退化或端到端无收益则否决。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/featherless-ai/LoD-paper)：已回读仓库标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/LoDAttention-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/LoDAttention/精读|完整精读与原文]]
