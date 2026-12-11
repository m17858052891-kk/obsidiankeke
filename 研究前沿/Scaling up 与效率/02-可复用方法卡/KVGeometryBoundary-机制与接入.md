---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2607.17019"
module_id: "module:KVGeometryBoundary:mechanism"
local_validation: "未运行"
---

# KVGeometryBoundary：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/KVGeometryBoundary/精读|Regularize or Localize: When Training-Time KV-Cache Geometry Pays Under Quantization]]（v2）。检验表示几何改善是否真能降低量化损伤，保留量化方案依赖的负结果。

## 输入、输出与采用边界

- 输入：模型隐藏/KV表示及确定量化方案。
- 输出：几何与量化收益的对照诊断。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：Scaling up中的低精度、几何诊断与质量成本评估。

## 计算与训练机制

CE加随机投影SIGReg，后续直接正则K/V并开放主干；对照冻结主干预测/解码和LoRA改造。分别比较per-token/per-channel与KIVI式量化，计入全精度质量代价。

采用边界：小规模单架构；没有QAT及简单均值/协方差惩罚对照；几何—质量相关非中介因果证明。不能只拿最大倍数描述压缩收益。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【边界】110M/10Btokens/3seed下，3bit无分组对称per-channel损伤降4.3–7.9倍，per-token反而较差，完整模拟KIVI接近平手。平均cos下降不等于白化：K谱更平但V更集中。

定位：§3、§5.5表3–4、§6、§7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定模型和具体量化器，比较无正则/简单矩约束/SIGReg，总NLL从原始fp基线计而非各自fp；若只改善proxy而最终精度/延迟不变则不采用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/libophd/code-regularize-or-localize)：README说明为精选结果及脚本；不等于所有实验可复现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/KVGeometryBoundary-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/KVGeometryBoundary/精读|完整精读与原文]]
