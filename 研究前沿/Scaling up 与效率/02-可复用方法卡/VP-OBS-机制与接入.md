---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.03959"
module_id: "module:VP-OBS:mechanism"
local_validation: "未运行"
---

# VP-OBS：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/VP-OBS/精读|VP-OBS: Visual Token Pruning with Multi-Objective Optimal Brain Surgeon]]（v1）。把token选择与attention质量补偿放在同一二次重构目标中。

## 输入、输出与采用边界

- 输入：稠密参考层的embedding、注意力、value和保留预算K。
- 输出：token子集与正质量权重。
- 耦合依赖：需要参考层探针、N² Gram及QP；输出保真只在局部线性化附近，迁移到行为序列未验证。
- 接入位置：序列压缩、候选token精排的效率储备。

## 计算与训练机制

覆盖核、attention分母及输出偏差组成H=G+lambdaI；Schur增益配逆密度kernel coverage贪心选token，选后解m>=.01的QP，再向保留key的logit注入log(m)。可以独立对照选择器和质量补偿；特征回收属于另一可选变体。

采用边界：原文阶梯中的百分数有累计与逐步口径混用，此处以实际保留率与因子比较为准。编译bit-exact指与未编译相同实现，不能推断剪枝对dense输出完全不变；probe保真不保证所有未来query。

## 效果证据和最小采用

【18组合消融】干净剪枝CKC+QP保留91.29%原任务综合表现，Joint+QP88.90%、ERA+QP88.60%；质量补偿边际平均89.62→90.89%。【系统】selector热调用14.71→4.51ms，decode42.07→38.13ms，不能说整个模型快3.26倍。

定位：§3式1–10/算法1、§5完整因子分析、§4.4、附录S6/S10定位。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定token-layer预算，比较均匀/近期/注意力top-k、coverage选择、再单独加入质量QP；测未来query偏移、任务loss和P99，selector耗时必须计入。预算待确认，未运行。

代码入口核验：原文链接待静态核验；未执行。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/VP-OBS-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/VP-OBS/精读|完整精读与原文]]
