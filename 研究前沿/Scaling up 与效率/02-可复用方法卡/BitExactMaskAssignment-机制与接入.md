---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2612.06804"
module_id: "module:BitExactMaskAssignment:mechanism"
local_validation: "未运行"
---

# BitExactMaskAssignment：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/BitExactMaskAssignment/精读|Faster Mask-Aware Label Assignment for YOLO Instance Segmentation without Changing a Single Bit]]（v1）。保持数值敏感的矩阵乘法形状，只优化后续可精确等价的稀疏计数。

## 输入、输出与采用边界

- 输入：原算子、固定输入及执行条件。
- 输出：带适用域回退的等价加速。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：推荐训练/推理算子的等价优化与回归验收储备。

## 计算与训练机制

保留上游GEMM操作数及chunk形状，按整数裁剪窗计算掩码交集；支持域之外回退原实现，按源文件hash匹配版本；先逐位对等再计时。

采用边界：等价仅同硬件软件受支持域；不能推断跨设备逐位一致。端到端均值耗时和step中位数不同，测试含合成与短训。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【等价与成本】表2 CUDA90配置零差异，另一分块方案33个差异；小目标6.1→2.0ms，但大目标FP32 9.3→9.4ms。§6小调用可慢17.5%。

定位：§2–4、表1–2、§6–8。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：冻结真实张量回放，先逐元素核对分块、dtype、tie和边界，再测端到端吞吐尾延迟与峰值显存；若加速只在微基准或改变决策则不替换。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/darkstar1227/bit-exact-mask-assigner)：README列code/pair_overlaps_patch.py、code/README.md及原始实验目录；未运行回归。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/BitExactMaskAssignment-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/BitExactMaskAssignment/精读|完整精读与原文]]
