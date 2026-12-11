---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2610.30825"
module_id: "module:BGAFlow:mechanism"
local_validation: "未运行"
---

# BGAFlow：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/BGAFlow/精读|Bezier-Guided Adaptive Flow for Cross-domain Sequential Recommendation]]（v2）。从跨域Bezier参考出发，用任务梯度教师教状态条件残差，而非学习重复已知切线。

## 输入、输出与采用边界

- 输入：双域行为表示、训练期profile、共享语义原型和目标item。
- 输出：自适应跨域表示。
- 耦合依赖：双域可配对、语义空间与profile质量；推理无目标梯度。
- 接入位置：多场景接受度/行为序列的跨域迁移。

## 计算与训练机制

原型分布JS重叠与condition余弦预测T∈(0,1)。B(t)为二次Bezier；z(s)=B(sT)+delta(s)。训练在参考终点算一次负梯度并clip/stopgrad作d，教师轨迹B(sT)+eta*T*a(s)*d，a=3s²-2s³；学生G用当前状态/时间/原型反馈拟合d并积分残差。

采用边界：理论光滑性不等于业务训练稳定；一次教师方向与多步推理的分布差异待测；LLM profile和额外步数增加成本。

## 效果证据和最小采用

【消融】去task-guided FM全部八指标下降，但Book NDCG10仅.2948→.2945；去smoothness反升.2951。对Closed-form最大HR+4.42%/NDCG+8.02%，优于参数匹配MLP；对Bezier tangent flow NDCG+1.04%–3.76%。曲线无统一置信区间，不能断言每差值显著。

定位：§3.4式7–24、§4.3消融/固定horizon/匹配MLP。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先比较双域预训练、线性插值、闭式Bezier、同参数一步MLP，再加残差flow；同额外计算预算评估逐域负迁移、冷人群和P99。预算待确认，未运行。

代码入口核验：原文代码链接待逐文件核验。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/BGAFlow-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/BGAFlow/精读|完整精读与原文]]
