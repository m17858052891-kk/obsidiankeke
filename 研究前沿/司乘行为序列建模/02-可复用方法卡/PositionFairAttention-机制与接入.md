---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2606.02737"
module_id: "module:PositionFairAttention:mechanism"
local_validation: "未运行"
---

# PositionFairAttention：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/PositionFairAttention/精读|Attention Calibration for Position-Fair Dense Retrieval]]（v4）。调节池化token对历史分段的注意力，保留其原始self-mass。

## 输入、输出与采用边界

- 输入：序列池化注意力、分段与self位置。
- 输出：可控位置再分配的序列表示。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：长行为序列pooling、位置偏差诊断与压缩。

## 计算与训练机制

仅文档侧池化token：按basket内原权重比例分配总质量，非self总质量为1−as，self保持as；或用固定w。与原分布按λ混合，控制强度/层数，不改query编码。

采用边界：位置重要性未必应均匀，推荐近因性与文档检索不同；只校准pool注意力，不能当所有attention通用修复。跨语言索引成本很大。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【迁移边界】配置在FineWeb-PosQ选，PosIR跨10语言31域核验；NanoBEIR短文gte nDCG变化≤.15点，bge保self版本−.27/.28对uniform−.72。保留一般检索质量是独立检查，不用位置公平替代质量。

定位：§3.2–3.3、§6–7、表3及附录B。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定模型/候选，对同语义事件改变位置的配对样本测质量；比较原始、分段平均、uniform和self-preserving，保留真实时间顺序测试。若抹掉真实时效性则不采用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/impresso/fair-sentence-transformers)：已回读仓库标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/PositionFairAttention-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/PositionFairAttention/精读|完整精读与原文]]
