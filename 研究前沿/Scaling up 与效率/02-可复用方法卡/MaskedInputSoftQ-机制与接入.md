---
type: "方法卡"
status: "待验证"
created: 2026-12-09
paper_id: "arxiv:2606.06888"
module_id: "module:MaskedInputSoftQ:mechanism"
local_validation: "未运行"
---

# MaskedInputSoftQ：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/MaskedInputSoftQ/精读|Data-Constrained Language Model Pretraining: Improved Regularization and Scaling Laws]]（v3）。有限唯一数据反复训练时，掩码输入辅助损失改善泛化；SoftQ用容量与唯一数据耦合拟合扩容收益。

## 输入、输出与采用边界

- 输入：有限唯一训练集、容量/epochs网格、掩码辅助目标。
- 输出：数据效率训练方案与耦合scaling曲线。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：长行为序列重复训练、样本降采样后正则化与scaling规划。

## 计算与训练机制

在强weight decay基线上，逐序列采样mask比例并随机替换输入，训练 L=NTP(x)+lambda NTP(masked x)，每批两次前向，推理不变。区分唯一token U与总训练token U×epochs。SoftQ拟合 E+(A/N^rho+B/U^{rho/(1+alpha)})^{alpha/rho}，五参数以平滑瓶颈连接模型受限与数据受限。

采用边界：每格重度调参，增算力换数据效率，非算力节省方法；小规模固定架构、优化器，外推到业务需重拟合。AR与扩散loss估计口径不同，不能仅凭数值认定架构胜负。

最小采用单元以首验中的必要机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

72M–1.4B、100M–400M唯一数据网格；保留400M网格拟合RMSE SoftQ0.00595 vsChinchilla0.03106。1.4B/100M BoolQ0.4511→0.5529但PiQA略降；约1.3倍唯一数据等效来自无限模型渐近拟合，不是直接节省30%真实数据的普遍证明。

定位：§3.2辅助目标；§3表1；§4 Eq4与表2。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：回应近期有限数据下的迭代问题：固定数据与总训练计算对比辅助目标，原文数据等效收益不能当作免费算力收益；固定唯一用户/时间覆盖与自然验证集，比较强正则基线、同计算额外训练、掩码辅助；以保留规模轴验证SoftQ外推，若收益只来自更多计算或稀有行为退化则不采用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/yixinw-lab/dc_pretrain)：已回读标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/MaskedInputSoftQ-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/MaskedInputSoftQ/精读|完整精读与原文]]
