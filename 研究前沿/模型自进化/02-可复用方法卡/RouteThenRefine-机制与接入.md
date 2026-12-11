---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.03260"
module_id: "module:RouteThenRefine:mechanism"
local_validation: "未运行"
---

# RouteThenRefine：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/RouteThenRefine/精读|Route-then-Refine: Decoupling Routing from Adaptation for Few-Shot Continual Learning of Vision-Language Models]]（v1）。把专家路由留在冻结公共空间，在各任务适配空间内重新拟合分类器，区分路由错误和识别错误。

## 输入、输出与采用边界

- 输入：CLIP、已知类名/任务构成、每类K样本、历史冻结特征。
- 输出：共享冻结路由原型及每任务adapter–classifier对。
- 耦合依赖：提前知道全类名和任务结构；历史冻结特征持续保留，非零回放存储；推理对已学任务有冻结和适配两路编码
- 接入位置：多场景专家选择和模型持续适配，潜在迁移至应答/接受率多场景模型。

## 计算与训练机制

先用当前图+过去每类一条特征适配类名/EOS文本LoRA；然后在全部历史冻结特征上重新拟合路由prototype shift。当前视觉adapter对固定文本prototype训练，冻结后再以其表示拟合分类prototype shift。两次refit均CE+shiftL2+对zero-shot方向cos惩罚，但路由跨全部已到类，分类只当前任务；旧adapter和分类头之后不改。

采用边界：公开类名与任务集有先验、固定任务顺序；较高shot时zero-shot迁移不总最佳。route/refine收益需配套classifier，不能把所有增益归给adapter；显存稳定不代表模型/特征存储随任务数不长。

## 效果证据和最小采用

【few-shot离线】X-TAIL 1shot Last70.0 vs最强64.6，16shot84.1 vs83.1；表5 1shot去classifier-refit67.78，去adapter68.97，全法69.99。多数表单run，三数据抽样最大std .7且只有部分设置完整重跑baseline。固定旧模块仍可因路由变化退化：16shot某旧任务峰值下降最大.77pp。训练峰值显存10.90–10.98GB，排除测试评估。

定位：§4式1–4；§5表3–11、显存测量；§3诊断对照。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定专家容量与每场景样本量，做冻结/适配路由×原/重拟分类头对照；分开记录oracle路由识别率、路由错误、最终指标与存储成本。若收益来自分类器重拟且路由无需变则采用最小组合。场景划分、数据和预算待确认，未运行。

代码入口核验：未核实作者完整实现入口。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/RouteThenRefine-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/RouteThenRefine/精读|完整精读与原文]]
