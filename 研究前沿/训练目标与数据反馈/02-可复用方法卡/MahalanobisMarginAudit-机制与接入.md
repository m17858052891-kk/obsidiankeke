---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2612.10430"
module_id: "module:MahalanobisMarginAudit:mechanism"
local_validation: "未运行"
---

# MahalanobisMarginAudit：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/MahalanobisMarginAudit/精读|A Mahalanobis Margin Bound on Task Confusion in Pretrained Class-Incremental Learning: From Infeasibility to Exponential Attenuation]]（v1）。把持续学习误差分成优化遗忘与表示造成的任务混淆；真实数据未验证理论指数率及相对简单代理的额外预测价值。

## 输入、输出与采用边界

- 输入：冻结表示、任务划分、训练集类统计与多个预算检查点。
- 输出：表示混淆与优化误差的分离诊断。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：模型增量训练前的表示与优化瓶颈诊断储备。

## 计算与训练机制

用训练特征估计任务质心和收缩协方差，计算最小跨任务 Mahalanobis 间隔 gamma_min。高斯原型 LDA/QDA 且任务内散度足够小的理论中，任务混淆上界含 exp(-gamma_min/8)；将该项与有限预算优化遗忘项分开。间隔是条件诊断，不是任意 softmax 头的通用性能定律。

采用边界：只有 12 个相关配置，p 值非聚类稳健；旧图例/已接受分析与修正结果并存。不能使用原来的显著性或宣称剪裁已证实更优 scaling。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

修正后 12 配置 softmax 拟合斜率 -0.012，CI [-0.019,-0.004]，不等于理论 -1/8；真实散度比 2.1–4.7 超出要求。控制简单代理后新增解释量 Delta R2=0.001、p=0.857；作者撤回不可追溯的原比较。单位一致的训练计划下剪裁与未剪裁衰减率相近。

定位：§3–4 条件定理；§5 regenerated analysis、表5、附录K/L。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先比较最小间隔、线性探针准确率和简单类间/类内距离对未来时间切分效果的预测力；固定训练预算，未超过简单代理则不引入复杂诊断。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/miladkhademinori/mahalanobis-margin)：已回读标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/MahalanobisMarginAudit-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MahalanobisMarginAudit/精读|完整精读与原文]]
