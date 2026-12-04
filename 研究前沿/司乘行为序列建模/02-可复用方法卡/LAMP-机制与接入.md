---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.41409"
module_id: "lamp-method"
local_validation: "未运行"
---

# LAMP：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/LAMP/精读|LAMP: Language-Aligned Multi-Intent Parallel Decoding of Semantic IDs for Generative Recommendation]]（v1）。先按完整物品代码计算每个意图分数，再混合意图；用训练期文本辅助任务改善多槽分化，并将目录评分成本显式保留。

## 输入、输出与采用边界

- 输入：历史标题、K个可学意图槽、训练可见物品OPQ码与文本。
- 输出：整码一致的意图混合目录得分和top-k物品。
- 耦合依赖：固定目录/码本；训练期文本grounding；O(NKM)完整目录评分；责任分配与均衡项
- 接入位置：复杂生成式序列推荐的多意图结构与服务代价研究

## 计算与训练机制

历史标题输入 Qwen3 0.6B，追加 K 个学习槽；每槽并行预测 M 个 OPQ 码位置。槽 k 对物品 i 的分数为 $s_k(i)=M^{-1}\sum_m\log p_{km}(c_m(i)|x)$，最终 $S(i)=\log\sum_k\pi_k\exp(\beta s_k(i))$。先组成同槽完整 code，再对槽做 mixture，避免先混合每一位后得到没有单一意图支持的 ghost tuple。

训练用 soft-winner mixture loss，把同一物品的整组代码监督分配给一致的槽；平均使用率平衡项只控制总体使用，不保证逐样本意图多样性。训练期的标题预测与 item-text→SID 对齐共用 code head；item 对齐只采训练可见目录，不能使用未来新物品。默认 K=4、M=32、每码 256 类。

推断一次 backbone 前向，不走自回归 beam；随后仍对整个目录进行 O(NKM) 查表评分/排序，不是与目录规模无关的免费召回。

## 效果证据和最小采用

§4 matched protocol 的三项 Amazon 2014 5-core、逐用户留一、3 种子：NDCG@10×100，Toys RPG 4.998→LAMP 6.490，Beauty 4.625→5.782，Sports 2.585→3.357。表 1 上半历史数字与下半重跑不能混成一套公平排名。

表 2 单种子机制实验：Toys 有 grounding 时 K1→K4 为 5.664→6.535，无 grounding 5.374→5.827；Beauty 无 grounding 4.888→4.863，说明多槽不独立保证收益。相同结构推断下 mean-CE 5.703 对 mixture 6.535，支持整码一致分配。更换 tokenizer 的比较说明收益并非仅来自 OPQ。

独占 RTX6000D，8 次预热、128 请求、已分词历史 CPU collate 到 GPU 再取 CPU top10：Toys p95 107.76→22.97ms，Beauty 104.93→21.47ms，Sports 244.34→20.52ms。

定位：§§2–4、6；表1matched block、表2；RQ4/RQ5。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定输入文本、代码本、backbone、真实目录与训练预算，先 K1/K4 × mean-CE/mixture；再做 grounding 的 2×2。时间切分确保目录与辅助采样只用当时可见信息。记录意图责任熵、相似槽、code collision、长尾与新物品效果；服务计时包含文本预处理和真实候选集合，给 P50/P95/P99 与内存。

代码入口核验：本轮原文未定位到作者可运行代码入口；全文算法与消融已核验，复现尚未执行。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/LAMP-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/LAMP/精读|完整精读与原文]]
