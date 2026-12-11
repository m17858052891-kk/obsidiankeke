---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2612.07580"
module_id: "module:LatentFailureDiagnosis:mechanism"
local_validation: "未运行"
---

# LatentFailureDiagnosis：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/LatentFailureDiagnosis/精读|Detection Is Free, Diagnosis Is Not:Externally Validated Failure Characterization for Latent World Models]]（v1）。分别评编码latent与预测latent对同一批真实执行计划的排序能力。

## 输入、输出与采用边界

- 输入：固定候选、已执行结果、编码器/预测器/代价。
- 输出：带干预验证的故障位置假设。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：模型自进化前的评估诊断、候选生成与排序误差拆分。

## 计算与训练机制

控制外观/动力变化，对固定计划在模拟器执行得到真结果，再比较用真实末帧编码与模型预测末latent的同一代价排序；随后encoder-only/predictor-only/全适配干预验证诊断，分解候选存在率与选中率。

采用边界：一个模型/环境；square同时改尺寸和动力，诊断规则在同移位上设计，不能当校准因果判据。轻微cog故障未检出，encoder与cost也未完全分离。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【反例】原世界成功计划可得83%但排第一45%；颜色变化probe R²仍.82–.86而成功.02。一步预测误差与成功相关.85，但不运行预测器的copy-last也.77；仅检测下降不足以定位原因。

定位：§2、§4.4–4.5图7、§6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定一批可验证候选/回放结果，分别用真实结果表示和模型预测排序；比较oracle候选存在与模型选中，定位表示、预测或打分。不可执行反事实时仅用已观测动作，不做因果外推。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；正文引用其他项目不等于作者已开源。未执行作者代码。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/LatentFailureDiagnosis-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/LatentFailureDiagnosis/精读|完整精读与原文]]
