---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2608.11690"
module_id: "module:LayerwiseReplayGeneralization:mechanism"
local_validation: "未运行"
---

# LayerwiseReplayGeneralization：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/LayerwiseReplayGeneralization/精读|Understanding Replay Generalization in Continual Learning: A Layer-wise Information-Theoretic Analysis]]（v2）。将回放代表性与下游参数对历史数据的依赖分层诊断。

## 输入、输出与采用边界

- 输入：新旧任务样本、回放buffer、分层表示和梯度。
- 输出：回放瓶颈与梯度兼容性诊断。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：增量履约/序列训练的回放选择与冻结层诊断储备。

## 计算与训练机制

在网络任意层拆prefix/suffix，分解旧任务总体表征与条件回放中心失配，以及suffix信息依赖；Wasserstein界把表示差异乘下游敏感性，支持不重叠分布。SGLD分析用梯度协方差描述联合更新，提出任务梯度对齐诊断。

采用边界：相关诊断不是因果模块收益；SGLD专属理论不能直接套Adam。全量保留也可能因学到表示而有条件失配，不能把所有问题归因buffer大小。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

CIFAR100/TinyImageNet共24轨迹，控制任务/年龄后对齐与后续遗忘偏相关均负；加入旧准确率后减弱至−0.101到−0.393。

定位：§IV–V理论、§VI及表II。。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定回放预算，测各层表示差异和梯度冲突，再比较增加buffer、冻结浅层及调整混合比例；必须用后续真实时间段验证，不能只优化代理界。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；引用基线仓库不等于作者已开源，未执行作者代码。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/LayerwiseReplayGeneralization-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/LayerwiseReplayGeneralization/精读|完整精读与原文]]
