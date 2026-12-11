---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2608.06748"
module_id: "module:KReF:mechanism"
local_validation: "未运行"
---

# KReF：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/KReF/精读|KReF: Retrieval-Based Probabilistic Forecasting and Calibration]]（v2）。按预测发出时的特征检索已成熟残差，在局部与全局残差CDF间共享信息。

## 输入、输出与采用边界

- 输入：发出时原始分位点/尺度、已成熟真实结果、带时间窗的残差库。
- 输出：校准后的边际预测区间。
- 耦合依赖：必须保存当时原始预测，按target时刻成熟；相似旧状态需能重现。
- 接入位置：等待/接驾/履约时间分布的延迟反馈校准。

## 计算与训练机制

存r(p)=Y-standardized minus issued q0(p)，只收u+j≤t的cell；按lead分桶，在原边界/宽度/log尺度特征检索邻居，构造加权local与uniform global CDF。取混合CDF的p分位点作加性修正，而非平均两个分位点；银行按时间与稳定ID采样。

采用边界：理论只适用可观测重复状态简化模型，非算法一般分布无关覆盖保证；只有边际非轨迹联合覆盖。检索计算及陌生状态均可能成为瓶颈。

## 效果证据和最小采用

【匹配消融】dynamic mixture对global24/24胜、IS均降6.93%；却只8/24胜local，平均IS差2.90%，换得90%覆盖误差2.21→1.00pp。PatchTST迁移覆盖误差4.54→1.48pp，但IS平均变差.40%。

定位：§3.2、表3–4、§7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：按真实时钟回放并冻结预测快照，对比无校准、全局、局部、混合及静态库，测coverage、interval score、尾部宽度和检索成本；不得用未来完成结果校准过去。预算待确认，未运行。

代码入口核验：未完成官方代码逐文件核验。 原文代码线索：https://github.com/jinsaaang/rccp/tree/8536f40bea3ad266b7e47dbc88eb45a0bbfef267。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/KReF-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/KReF/精读|完整精读与原文]]
