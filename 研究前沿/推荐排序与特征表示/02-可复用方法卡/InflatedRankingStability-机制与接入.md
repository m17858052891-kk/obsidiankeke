---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2506.02257"
module_id: "module:InflatedRankingStability:mechanism"
local_validation: "未运行"
---

# InflatedRankingStability：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/InflatedRankingStability/精读|Assumption-free stability for ranking problems]]（v2）。允许近并列处返回稍大的候选集合，换取扰动稳定性。

## 输入、输出与采用边界

- 输入：候选分数及扰动容忍ε。
- 输出：稳定候选集合或名次范围。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：近分候选稳定重排、实验模型排名与策略候选集合。

## 计算与训练机制

定义inflated top-k：分数向量到候选具有ε间隔的区域距离小于ε即纳入；前k−1之外在边界尾部做inflated argmax。完整排序递归保留兼容排列，输出可能名次范围。与满足分数稳定条件的学习器组合得到无数据分布假设的排序稳定性。

采用边界：稳定不等于排序正确或收益更高；代价是返回大于k的集合/多个排列。标题无假设不等于任意不稳定打分器也有保证。历史2025首发，本次收录修订。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

Netflix表1平均集合20→21.22，最大不稳定度0.853→0.038；模拟完整排序候选排列均值1→1.76，平均不稳定度0.1757→0.0162。

定位：§2–5定义与命题、§6表1–2。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定打分器做数据重采样，比较硬top-k与膨胀集合的抖动、覆盖和额外候选成本；最终若仍必须选唯一动作，需要独立决策规则。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/jake-soloff/stability-ranking-experiments)：README列topk-exp.py及full-ranking-experiment.py；仅静态入口核验，未执行。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/InflatedRankingStability-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/InflatedRankingStability/精读|完整精读与原文]]
