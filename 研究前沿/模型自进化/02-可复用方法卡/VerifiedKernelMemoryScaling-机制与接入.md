---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.04978"
module_id: "module:VerifiedKernelMemoryScaling:mechanism"
local_validation: "未运行"
---

# VerifiedKernelMemoryScaling：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/VerifiedKernelMemoryScaling/精读|Agent Memory Scaling Laws for Verified Trainium Kernel Generation]]（v1）。在固定可验证任务上用规范似然增量挑选记忆示例，评价含prefill的求解成本。

## 输入、输出与采用边界

- 输入：已验证训练案例、未实现目标规范、参考模型logprob。
- 输出：选定curriculum及到首次合格解的成本。
- 耦合依赖：固定契约/验收规则，示例不含目标答案；规范likelihood只是跨模型代理。
- 接入位置：AutoResearch案例检索、冻结评估器及实验验收机制。

## 计算与训练机制

specLift为加入候选记忆前后目标规范每token logprob差，贪心按新集合增量选例；求解每次过形式验证及不可改契约/禁旁路等门槛。统计输出token、prefill和执行速度，独立算一次性建库成本。

采用边界：相关和有限范围幂律不等于通用记忆scaling规律；总成本最优不一定是最大记忆；LLM residual judge仍有误差。

## 效果证据和最小采用

【主实验】18训练算子池，主要四个held-out算子；specLift与Opus log加速r=.95，精选最低总求解成本约.48×，包括prefill但不含建库。形式验证本身曾被标量旁路/改契约利用，后补验收门槛。

定位：§3.2/3.3、§4、附录D.2/D.9。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定任务、验收、token与调用预算，比较随机/语义相似/specLift案例，计入建库+prefill+验证，留出不同任务族；若只对四类复用成立则储备不扩推。预算待确认，未运行。

代码入口核验：原文官方入口待静态核验，未执行。 原文代码线索：https://github.com/awslabs/AutoHelix；https://github.com/awslabs/AutoHelix/releases/tag/v0.1.0；https://github.com/awslabs/AutoHelix/tree/main。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/VerifiedKernelMemoryScaling-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/VerifiedKernelMemoryScaling/精读|完整精读与原文]]
