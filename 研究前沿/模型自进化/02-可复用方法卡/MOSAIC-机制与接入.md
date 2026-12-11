---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.05488"
module_id: "module:MOSAIC:mechanism"
local_validation: "未运行"
---

# MOSAIC：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/MOSAIC/精读|Similar yet Better Apart: Learning Routable and Specialized CLIP Experts for General Continual Learning]]（v1）。按类别相似性和竞争关系分配专家，并冻结共享LoRA基。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：多场景共享/专属参数和专家自进化储备。

## 计算与训练机制

类别视觉分布、CLIP响应和文本原型给affinity，双向混淆给competition；分位排名加负载惩罚永久分配owner。warm LoRA经SVD冻结A，只更新owner的B；用类别posterior映射owner路由，class与owner联合监督。

采用边界：表3Accuracy列完整模型用stream AUC、其他用session平均，不能直接比较该列；可比较末次ACC。类别固定owner、温启动和视觉文本双支路耦合；随机分配差距小，不能将全收益归于分配规则。

## 效果证据和最小采用

【消融】ImageNetR末次80.267，随机owner79.889，差仅.38pp；持续更新共享基64.550。CIFAR诊断直接用router类别头优于完整硬路由。

定位：MOSAIC方法三节、表3及消融。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定专家数和总参数，分别比较随机/相似/竞争分配与共享基冻结；必须增加直接router头基线，检查旧场景遗忘、冲突和P99；若专家不胜router就不部署专家层。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/qicheng04ruoguchai/MOSAIC-CLIP。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/MOSAIC-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/MOSAIC/精读|完整精读与原文]]
