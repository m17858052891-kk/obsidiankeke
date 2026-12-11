---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2607.01480"
module_id: "module:ProceduralMemoryDistillation:mechanism"
local_validation: "未运行"
---

# ProceduralMemoryDistillation：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/ProceduralMemoryDistillation/精读|Procedural Memory Distillation: Online Reflection for Self-Improving Language Models]]（v2）。把跨轮失败与成功经验压缩成程序性记忆，训练期蒸馏进学生。

## 输入、输出与采用边界

- 输入：训练轨迹、真实验证反馈及跨轮记忆。
- 输出：无需推理期记忆的更新学生。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：模型自进化中的实验经验积累与训练期经验蒸馏。

## 计算与训练机制

学生反复采样并获得可验证反馈；逐题experience/insight及跨题behavior组成记忆，教师在学生轨迹上读取训练期记忆，reverse-KL更新学生，随后继续积累经验。分别比较瞬时反思、冻结记忆、冻结模型和共同更新。

采用边界：默认全局behavior由GPT-5.4抽象，非完全无外部教师自演化；同训练配置不等于同总调用成本。可执行/选择题反馈不直接等于离线推荐收益。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【分解对照】表3 Qwen3 SciKnowEval SDPO74.4、瞬时反思75.7、PMD77.2；LiveCodeBench47.9/48.1/51.7。表2第二模型亦有整体增益。

定位：§3–4、表2–3。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先固定可验证任务、教师和总token预算，对比无持久记忆、跨轮记忆、冻结记忆与更新记忆；用未见任务测成功率、成本和错误经验传播，若收益只来自额外教师调用则不归因记忆共演化。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；正文引用其他项目不等于作者已开源。未执行作者代码。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/ProceduralMemoryDistillation-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/ProceduralMemoryDistillation/精读|完整精读与原文]]
