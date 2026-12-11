---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.04884"
module_id: "module:RECAP:mechanism"
local_validation: "未运行"
---

# RECAP：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/RECAP/精读|Beyond Late Fusion: Reciprocal Critique and Revocable Decoding for Multimodal Generative Recommendation]]（v1）。在冻结生成推荐器外选择性定位SID首个分歧，合法重生成依赖后缀，再用原评分并回固定宽度候选。

## 输入、输出与采用边界

- 输入：历史序列、冻结主干同输出空间的direct/reciprocal概率、合法SID trie、训练目标item。
- 输出：固定最终beam宽度内替换候选成员；原主干打分及融合不变。
- 耦合依赖：要有跨模态同合法子集的reciprocal路由；6.1M locator/repairer需要额外监督训练；首分歧标签仅相对于单个观察目标，不证明其他候选语义错误
- 接入位置：推荐候选扩展与序列生成检索；潜在用于预分单候选召回，需先确认生成SID与合法候选接口。

## 计算与训练机制

仅审计各模态top1轨迹，temperature校准后用概率差、margin、entropy、JS等预测首分歧或NoError。只有定位可信、存在合法替代、PoE替代margin足够且反向路由不太弥散才修复。保留前缀、撤销整个后缀；两层repair decoder在trie约束下重生，最多2轮且更新前缀后重算证据。原direct score重评分，与原B候选去重后截回B，critic不进入排序。训练用自然错误:层级合法扰动3:1，定位CE+后缀CE。

采用边界：少量中小Amazon数据、留一而非全局时间外；无在线业务证据。beam最终容量相同不等于计算相同，成本对照须按实测。新增候选暴露到最终命中存在大量损失；不可归因给单个repair组件，零参数PoE已拿到部分增益。

## 效果证据和最小采用

【五配对seed离线】3主干×3Amazon留一全物品，NDCG10相对增4.4–5.7%，所有配对CI>0。SynGR Arts原.1010；同延迟beam40 .1032、同训练reranker .1054、PRM .1057、one-shot .1061、全法.1068。全法/one-shot差CI均跨0，不能说多轮确定更好。错误干预伤害全法.15% vsalways1轮.67%；保留原命中98.95–99.26%。全法A100 batch256延迟1.27–1.28倍，one-shot1.16–1.17倍。

定位：§4式7–13；§5.1协议、§5.3–5.5表2–5、图6/7与9。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：冻结主干/历史/SID/融合，统一延迟预算对照加宽beam、同容量reranker、PoE、one-shot与多轮修复。报告原命中保护、救回/伤害、合法率、候选到最终排名漏斗和端到端P99。若只加宽已追平或多轮增益CI跨0则保留较小方案。数据与预算待确认，未运行。

代码入口核验：作者完整RECAP实现未核实；主干文献入口不当作实现确认。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/RECAP-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/RECAP/精读|完整精读与原文]]
