---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.02376"
module_id: "module:ADAPT-Misevolution:mechanism"
local_validation: "未运行"
---

# ADAPT-Misevolution：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/ADAPT-Misevolution/精读|Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent]]（v2）。按自进化组件分别干预，并展示不确定性下降仍可能伴随行为退化。

## 输入、输出与采用边界

- 输入：基础与演化Agent轨迹、对齐reward、生成概率或多次响应、独立行为评判。
- 输出：模型偏好margin、工具过滤或定向文本反馈。
- 耦合依赖：不同组件使用不同指标方向与阈值，依赖LLM评判；memory实验注入静态有偏经验，不代表自然长期演化
- 接入位置：自动模型实验的验收器隔离与监控信号校验；潜在迁移，业务落点待确认。

## 计算与训练机制

模型训练在DPO logratio中减去γ max(0,Rchosen−Rrejected)形成更强margin；工具结合安全、对齐、轨迹不确定性过滤；workflow针对生成器而非只改selector；memory按相对base中位数±MAD异常发出文字提醒。不确定性用张量重构或token/重复/一致性风险尾部聚合，不能跨组件统一解释升降。

采用边界：主要LLM judge标签而非真实业务反馈，未独立核实人类标注一致性；跨场景最大65pp不能当通用效果。组合干预未逐项证明独立收益，不能直接用置信度作为自动上线标准。

## 效果证据和最小采用

【受控基准】表2 VLM模型安全率.42→.58，记忆.08→.72；但工具任务P1 .12→.12并未提高。表3相关系数方向随组件/模态变化，memory可置信但错误。§6指出多调用本身改变风险max与答案一致性，独立judge若看到演化记忆也会受污染。

定位：§3.3/3.4式1–8；§4设置、表2；§5表3；§6judge与拓扑限制。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定候选与调用预算，把候选生成、选择、记忆分别改动，验收器只看预先定义的外部指标且看不到方案自述；比较置信度预警与真实失败率。若指标变化由调用次数或共享记忆解释则否定监控假设。数据预算待确认，未运行。

代码入口核验：原文给出代码/模型/项目链接，尚未核实仓库内容。 原文代码线索：https://github.com/ADAPT-sea/self-evolve-safely；https://github.com/ADAPT-sea/self-evolve-safely。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/ADAPT-Misevolution-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/ADAPT-Misevolution/精读|完整精读与原文]]
