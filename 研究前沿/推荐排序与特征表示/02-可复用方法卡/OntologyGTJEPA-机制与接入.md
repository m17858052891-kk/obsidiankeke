---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.11450"
module_id: "module:OntologyGTJEPA:mechanism"
local_validation: "未运行"
---

# OntologyGTJEPA：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/OntologyGTJEPA/精读|Rethinking Tabular Foundation Models for Decision Making with Enterprise Data: Ontology Renormalization for Transferable Representations]]（v1）。把异构表映射到稳定语义组，再做组级JEPA迁移。

## 输入、输出与采用边界

- 输入：异构schema及人工语义映射。
- 输出：固定坐标组表征与迁移预测。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：预分单/换车/升舱表单间异构字段迁移储备。

## 计算与训练机制

人工定义G个持久语义组，字段经mask attention汇成组向量；损坏上下文预测EMA目标组表征，停止目标梯度。冻结骨干，仅用源项目标签训练浅头，留一项目评估。

采用边界：没有union-of-columns或随机分组对照，不能归因本体分组；无标签目标特征可能参与预训练，是label-only holdout非完全未见域。专有数据、小规模，未证明决策净收益。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

10项目平均AUC0.657→0.686，7/10改善；双方均为同分组布局，对照只支持该布局下SSL收益。

定位：§2、§3图2及§4局限。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定字段分组，对比无SSL、组JEPA、随机组和统一字段模型；同时做含/不含无标签目标数据两协议，验证校准与目标域泛化。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；引用基线仓库不等于作者已开源，未执行作者代码。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/OntologyGTJEPA-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/OntologyGTJEPA/精读|完整精读与原文]]
