---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.06223"
module_id: "module:LeVJEPAScaling:mechanism"
local_validation: "未运行"
---

# LeVJEPAScaling：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/LeVJEPAScaling/精读|Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning]]（v1）。同时拟合重复数据折扣与容量项，用留出规模训练检验算力分配预测。

## 输入、输出与采用边界

- 输入：多模型规模/数据子集/训练进程的loss与FLOPs。
- 输出：有适用范围的经验scaling曲线。
- 耦合依赖：固定视频配方与数据混合；需统一loss标尺、停止规则及重复数据定义。
- 接入位置：推荐/序列模型scaling实验设计与预算分配。

## 计算与训练机制

拟合loss=E+A*N_eff^-alpha+B*D_eff^-beta，显式折扣重复访问与超额容量；再按每模型FLOPs及数据次数优化算力配置。将one nominal pass单独拟合，不把重复clip当全新数据。

采用边界：小loss预测误差可放大为巨大算力误差；两law在当前尺度差异不足区分，不能据此宣称JEPA普适比自回归好或直接套用推荐数据。

## 效果证据和最小采用

【留出验证】18拟合run，四个ViT-L子集run留出：全检查点MAPE1.31%、收敛1.16%；leave-one-run-out1.75%。联合alpha.264/beta.326，nominal-pass .251/.514；nominal pass仍只有约73%新片段。作者估计外推100倍算力可有约30%算力预测不确定性。

定位：§3.3、§5表4、§8局限。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先建立数据量×容量×训练遍数网格并留出完整run，而非随机checkpoint；真实未来目标验证预训练loss关联，做预算regret及外推区间。预算待确认，未运行。

代码入口核验：原文官方入口待静态核验，未执行。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/LeVJEPAScaling-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/LeVJEPAScaling/精读|完整精读与原文]]
