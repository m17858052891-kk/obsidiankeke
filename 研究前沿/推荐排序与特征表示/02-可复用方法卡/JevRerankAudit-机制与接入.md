---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.37664"
module_id: "jevrerankaudit-method"
local_validation: "未运行"
---

# JevRerankAudit：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/JevRerankAudit/精读|A Comparative Reproducibility Study of Jev and Leading Reranking Models]]（v1）。用相同候选对比逐项二值、逐项等级期望与全列表 Choice，并把长上下文失败和成本协议单独报告。

## 输入、输出与采用边界

- 输入：相同BM25 top100文档、固定相关等级、查询与模型版本。
- 输出：二值/等级期望/Choice排序、失败回退与成本。
- 耦合依赖：同候选文本预算；版本固定；总上下文字节分层；API与本地硬件分开计时
- 接入位置：候选交互和点式/列表式评分协议的负结果研究

## 计算与训练机制

Jev 提供固定答案类型的非文本生成 API：Noul 返回二值相关概率；Score 对 0–3 相关等级返回期望；Choice 对整组候选返回总和为 1 的选择概率。实验把这三个接口都用于 BM25 top100 重排，20 篇一批做逐项评分，全列表 Choice 则一次比较 100 篇。

Choice 归一化有竞争性，却不保证概率尾部的相对顺序能可靠刻画所有候选的相关等级。长文档的总字节数决定能否进入上下文，不只是候选数量；截断、滑窗和锦标赛各自改变信息与候选交互。

## 效果证据和最小采用

§3–5：14 个 TREC DL/BEIR/BRIGHT 数据集，同 BM25 top100、逐查询检验加 Holm 校正。Jev-Score 对 BM25 在 10/14 显著改善；对最强 baseline 6/14 未显著不同，这不是等效性证明。SciFact nDCG10 .795 对 GPT4o-mini-Score .740，但 BRIGHT Biology .285 对 .390，推理域仍有明显差距。

Native Choice 多域因上下文失败，主表在全失败时采用截断，必须读表注而不能当所有样本统一 Native。锦标赛能改善部分域，却仍在 Economics/EarthSci/Psychology/StackOverflow 溢出。表 3 的中位重排耗时 Jev-Score .74s、GPT4o-mini-Score16.87s、MiniLM .13s，API与本地GPU条件并不等价。

定位：§§3–6；表1–3；上下文失败消融。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在相同候选、同文本预算、固定版本下比较二值、等级期望和列表选择，分开统计调用失败、回退、截断后效果；按总 token/文档长度尾部分层。另做相同成本下更小模型对照与真实标签校准，只有服务全流程计时才可判断生产价值。

代码入口核验：作者仓库 https://github.com/alirezamirrokni/JevRerank；本轮未运行 API/仓库，原文实验成本不等于本地支出。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/JevRerankAudit-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/JevRerankAudit/精读|完整精读与原文]]
