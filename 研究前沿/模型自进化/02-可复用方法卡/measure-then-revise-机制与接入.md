---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.39968"
local_validation: "未运行"
---

# measure-then-revise：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/measure-then-revise/精读|Measure Then Revise: Budgeted Compute Routers From a Harness Self-Improvement Loop]]（v1）。把实测推理成本反馈给计算路由器改写，减少预算外候选。

## 输入、输出与采用边界

- 输入：候选配置、真实资源 profile、固定总预算。
- 输出：按成本反馈修订后的候选。
- 耦合依赖：可重复计量；源/终测隔离；同成本简单基线
- 接入位置：计算路由或自动实验的预算合规

## 计算与训练机制

**最小采用：**把候选实际测得的资源消费结构反馈到下一次修订，保存“有效但超预算”的原因。输入候选结构、分项资源 profile 和硬预算；输出定向删减/替换建议。可迁移到自动模型实验的配置修订，但 token→GPU时长或 p99 latency 的映射需要新测量。

**整包采用：**有状态计算 router 与在线 Agent runtime。依赖可靠资源计量、固定 executor、隐藏终测和同成本简单参考。原文作者仓库 `tradertanmay/measure-then-revise` 在本次 contents 和 README 请求均404，故未获取代码；不是已开源可复现状态。

## 效果证据和最小采用

GLM-5.3 六种子，搜索预算超限 38/72→2/72；保留集增益 11.6±2.9 vs 5.4±6.4 pp，但种子级差异区间跨 0。

定位：§3–5，Tables 2–3，§5.4.2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定 executor、任务分割与总预算，对比固定 effort、丢弃超预算、实测 profile 后修订；测违规率、总搜索成本、保留集质量和种子区间。若依赖测试反馈或不胜同成本简单参考，则不推进复杂 router。

代码入口核验：原文给出 GitHub 链接，但本轮 contents 与 README 核验均返回 404；未获取实现，不能标记代码可用。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/measure-then-revise-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/measure-then-revise/精读|完整精读与原文]]
