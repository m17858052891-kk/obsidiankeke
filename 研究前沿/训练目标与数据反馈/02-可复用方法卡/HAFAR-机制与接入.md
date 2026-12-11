---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.05834"
module_id: "module:HAFAR:mechanism"
local_validation: "未运行"
---

# HAFAR：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/HAFAR/精读|HAFAR: Hallucination-Aware Filtering and Augmentation Refinement for LLM-Augmented Recommender Systems]]（v1）。合成用户画像入训练前，按历史支持度和跨seed稳定性过滤；保留其泄漏和混杂教训。

## 输入、输出与采用边界

- 输入：用户历史与多seed结构化画像。
- 输出：被支持的合成正反馈边。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：行为摘要、用户表征或合成反馈的训练数据质检储备。

## 计算与训练机制

将画像拆为属性值claim；H=(C+0.5U)/N；先用户H阈值、再仅支持的liked_genre、最后跨seed至少50%复现，生成过滤后的正边。

采用边界：阈值在测试集扫，ML1M Gate1使用验证/测试期评分；主对照单seed，无等量随机过滤；低频出现不等于反证，标签未做人类核验。三个gate独立效果未确立。

## 效果证据和最小采用

【有限观察/负面证据】ML1M ARP 1781.5→1724.7，未增强1719.4；NDCG .2121 vs .2100，p=.45不能证明等价。Amazon配置还改变选品与训练轮数，不能识别filter效果。

定位：§3.4、§4.3、§6.3/6.5、表5。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：仅用打分前历史构造证据，训练/验证选阈值，最终测试封存；对照无增强、等量随机过滤、证据过滤，固定选品规则、训练步数和合成量，多seed看校准/覆盖/尾部；如收益依赖泄漏或训练量则否决。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/BaberFaisal/Hallucination-Aware-Filtering-for-LLM-Augmented-Recommender-Systems。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/HAFAR-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/HAFAR/精读|完整精读与原文]]
