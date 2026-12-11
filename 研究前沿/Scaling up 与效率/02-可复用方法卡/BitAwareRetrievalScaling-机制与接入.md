---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.05551"
module_id: "module:BitAwareRetrievalScaling:mechanism"
local_validation: "未运行"
---

# BitAwareRetrievalScaling：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/BitAwareRetrievalScaling/精读|Bit-Aware Scaling Laws for Memory-Bounded Dense Retrieval]]（v1）。固定索引字节预算下联合选择维数和精度，把低bit失真作为不能被维数完全补偿的项。

## 输入、输出与采用边界

- 输入：模型/维数/bit/库规模与完整索引内存成本。
- 输出：受预算约束的配置预测。
- 耦合依赖：主要规律拟合文档侧对称标量量化，OPQ/QAT不能强套相同g(b)。
- 接入位置：候选召回/序列压缩表征的scaling与量化。

## 计算与训练机制

D_eff=D*(1-exp(-kappa*b))，loss包含D_eff容量项、模型项、低bit floor和log库规模校正。固定payload Db优化时必须保留floor，否则错误偏向无限低bit；再加索引图/码本开销。

采用边界：曲线是经验模型非定理；低bit在OOD硬负例更易翻转，完整index/延迟均要测。只优化内存不自动最佳业务召回。

## 效果证据和最小采用

【留出配置】维数only RMSE.047、bit加法.023、effective.018、corpus-aware.014；budget regret .028→.004。10^7库8GB若计总索引，768-d int8变512-d；参数.43为当前数据拟合。另有leave-corner外推设计。

定位：式6–11、表3–4、固定预算与OOD结果。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同一编码器和候选库扫维数×bit，严格记payload/索引元数据/训练成本；留出新时间/城市做near-tie翻转、Recall/P99和预算regret验证。预算待确认，未运行。

代码入口核验：原文官方入口待静态核验，未执行。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/BitAwareRetrievalScaling-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/BitAwareRetrievalScaling/精读|完整精读与原文]]
