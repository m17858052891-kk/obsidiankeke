---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.03711"
module_id: "module:ReferenceCalibratedUnlearning:mechanism"
local_validation: "未运行"
---

# ReferenceCalibratedUnlearning：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/ReferenceCalibratedUnlearning/精读|How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies]]（v1）。用retain-only低秩代理校准遗忘训练终点，避免把目标行为抑制到比重训练参考还低。

## 输入、输出与采用边界

- 输入：原始base、retain/forget样本、完整模型、同来源retain-only LoRA代理。
- 输出：参考校准的停止点或蒸馏更新。
- 耦合依赖：代理与理想参考同初始化同retain目标；其行为近似需单独验证，不代表可替代完整模型
- 接入位置：模型纠偏/遗忘及自进化checkpoint验收，潜在迁移，业务落点待确认。

## 计算与训练机制

LRC只训retain LoRA，一次运行后三epoch概率平均。RGES在固定forget监控样本上计算双侧KS或逐对绝对PrivLeak*偏差，保存最小差checkpoint，连续2次不改善停止；同分选早。RGD从完整模型开始，以代理分布做forget-token正向KL，加retain CE；参考仅定义目标行为，不继续压低概率。

采用边界：初步有限遗忘基准，主要RGD表单seed，代理误差不构成严格遗忘保证。RGES实验仍跑完预算后顺序回放，不能把理论早停步直接算成实测节省。

## 效果证据和最小采用

【离线】TOFU代理构造为全量训练时间14.4–17.5%，MUSE48.5%；TOFU代理对真实作者ROUGE-L比retain-only低31.85/51.20点，不能部署替代。表3所有被测NPO/PALU轨迹组，proxy停止比最终步与base参考更接近目标。表4单学生seed，last3 RGD FQ39.35→RGES71.26，MU58.89→59.90；另一个teacher的MU反而略降。

定位：§4式1–3；§5表1–4与PrivLeak*式5。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先在可重训练的小任务上核对廉价代理与真正参考的逐样本行为差，再对同一训练轨迹比较最后一步、普通验证早停、参考差早停；同时评估目标纠偏与保留任务。代理只改善监控分数但伤保留任务则不采用。数据预算待确认，未运行。

代码入口核验：作者实现未核实。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/ReferenceCalibratedUnlearning-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ReferenceCalibratedUnlearning/精读|完整精读与原文]]
