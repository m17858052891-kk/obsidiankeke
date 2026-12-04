---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.00739"
module_id: "module:ParityReplay筛后日志偏差修复:mechanism"
local_validation: "未运行"
---

# ParityReplay筛后日志偏差修复：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/ParityReplay筛后日志偏差修复/精读|Parity Replay: Recovering Unfiltered Rollouts from Filtered LLM Self-Training Logs]]（v1）。从只保留混合成败的生成组恢复近似原始采样分布；主要价值是无偏估计，不是证明训练效果更好。

## 输入、输出与采用边界

- 输入：固定prompt/checkpoint的混合成败G条完整轨迹及二元verifier标签。
- 输出：m条近似原始分布回放、或有弃权精确回放。
- 耦合依赖：过滤机制和组大小已知；组内iid；完整记录；保留prompt频率另处理
- 接入位置：自训练日志复用时的评估偏差、奖励相关训练量估算

## 计算与训练机制

从只保留混合成败的生成组恢复近似原始采样分布；主要价值是无偏估计，不是证明训练效果更好。

## 机制

G为4倍数时从保留组抽一半，要求被丢弃半组的正确数为奇数；可用超几何奇偶条件采样实现，平均约2次尝试。使每个represented prompt的输出联合法接近m个新iid抽样；可追加按概率release获得条件精确而有弃权版本。

G16返回8时近似误差为O(1/G)；超过半组比例存在最坏分布下非零误差，不能任意增加回放量。

## 接口

输入：固定prompt/checkpoint的混合成败G条完整轨迹及二元verifier标签

输出：m条近似原始分布回放、或有弃权精确回放

依赖：过滤机制和组大小已知；组内iid；完整记录；保留prompt频率另处理

## 证据与边界

G16→8理论TV≤3.34%、网格最坏约1.39%；Qwen/DeepScaleR聚合countTV uniform5.50/10.68%降.60/.72%。但固定Pythia缓冲一次全网更新相对uniform改善CI含0，未过预设验证；priority稍高平均solve，不能称更好训练。整数microbatch预算.955误差反略高uniform.949，预设.25收益被排除。

仅校正已出现prompt内同checkpoint iid组且已知二元过滤规则，不能恢复完全丢失prompt分布或跨policy旧数据。TV界是组分布/有界统计，不保证有限buffer更低方差、长期梯度或模型收益。训练刻意优先少数成功有不同目标。

[[研究前沿/训练目标与数据反馈/01-论文原文与精读/ParityReplay筛后日志偏差修复/精读|全文精读]]

## 效果证据和最小采用

G16→8理论TV≤3.34%、网格最坏约1.39%；Qwen/DeepScaleR聚合countTV uniform5.50/10.68%降.60/.72%。但固定Pythia缓冲一次全网更新相对uniform改善CI含0，未过预设验证；priority稍高平均solve，不能称更好训练。整数microbatch预算.955误差反略高uniform.949，预设.25收益被排除。

定位：§3–5表1–7与§6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：未运行：保留一份未过滤新rollout作真值，对比uniform/parity/priority在成功分布、奖励相关token量、有限buffer梯度及下游训练的不同作用。只有统计偏差降低而accuracy无变时，定位为审计工具；记录全组是可行时更直接的对照。

代码入口核验：本轮未核验作者公开实现及其可运行性；实验未运行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/ParityReplay筛后日志偏差修复-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ParityReplay筛后日志偏差修复/精读|完整精读与原文]]
