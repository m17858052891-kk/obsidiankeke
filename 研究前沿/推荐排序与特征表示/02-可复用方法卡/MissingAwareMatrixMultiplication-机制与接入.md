---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.13042"
module_id: "module:MissingAwareMatrixMultiplication:mechanism"
local_validation: "未运行"
---

# MissingAwareMatrixMultiplication：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/MissingAwareMatrixMultiplication/精读|Beyond Imputation: Rethinking Matrix Multiplication under Missing Data]]（v1）。直接估计有缺失输入的矩阵乘积，而非先补全每个输入再相乘。

## 输入、输出与采用边界

- 输入：两矩阵、观测mask及收缩常数。
- 输出：缺失感知乘积与overlap稳定性信息。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：缺失表格交互或相似度计算方法储备；是否存在可用矩阵乘积接口待确认。

## 计算与训练机制

每个输出Cij按双侧可见/单侧可见/双缺失四种情况累加E[XY|observed]；双侧原乘，单侧X可见为X[μY+τ/vX*(X−μX)]，双缺失为μXμY+τ。边际矩用所有可见值，协方差用共同可见对的plug-in似然三次方程求候选根与边界最大值；按overlap/(overlap+λ)收缩后clip保持协方差正定。零协方差退化为均值补全乘积。理论MMSE针对同一pair-local信息与坐标独立，实际plug-in不继承无条件最优。

采用边界：工作模型要求mask与值独立、收缩维度可比较、足够overlap；相关矩阵元素的全局相容性及真实非随机缺失另核。算术O(rds)不保证比BLAS更快；短向量矩估计可能很不稳定。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

§5控制MCAR20%–70%及多种分布，表2高斯70%相对Frobenius误差M3 .346±.047，PICA .460±.041。图6/表7条件化在20设置均值误差均优于常数矩；收缩16设置改善、2平、2略差。Jester另先留出40%真实评分再mask训练，非真实MNAR缺失保证。

定位：§3式3–12、算法1；§4定理4.2；§5图6与附表2/7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定完整数据后受控遮盖，分别MCAR与贴近真实缺失机制，对照均值/模型补全乘积、零协方差和M3；测乘积误差、下游质量和成本。若实际缺失不满足条件或小overlap恶化则不采用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/SciYu/Inner-Product-Estimation)：该入口对应WWW2025内积矩阵估计论文，是相关方法实现，不是本篇缺失矩阵乘法的已核官方代码。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/MissingAwareMatrixMultiplication-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/MissingAwareMatrixMultiplication/精读|完整精读与原文]]
