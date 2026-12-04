---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01483"
module_id: "module:RISE-DMD黑盒奖励转蒸馏场:mechanism"
local_validation: "未运行"
---

# RISE-DMD黑盒奖励转蒸馏场：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/RISE-DMD黑盒奖励转蒸馏场/精读|RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization]]（v1）。从少步生成器自己的样本学习奖励改进的速度场，再用分布匹配更新实际部署生成器，无需对奖励反传。

## 输入、输出与采用边界

- 输入：少步生成样本、黑盒标量reward、带噪状态、reference及fake/reward速度场。
- 输出：奖励倾斜目标场和4步student更新。
- 耦合依赖：额外场网络/EMA；统一噪声schedule；多样性与独立质量评价
- 接入位置：非可微终局反馈向部署少步生成器转移

## 计算与训练机制

从少步生成器自己的样本学习奖励改进的速度场，再用分布匹配更新实际部署生成器，无需对奖励反传。

## 机制

每轮4步生成样本和奖励；FakeScore拟合当前student场，RewardScore在同样本上按r与1−r加权正负flowmatching，使用旧EMA作中心和固定reference正则；再冻结场，用更新EMA与FakeScore之差DMD更新student。

理想q_t∝p_student,t exp(2 E[r|x_t]/β)；reference将其与p_ref做几何混合，实践为近似目标。

## 接口

输入：少步生成样本、黑盒标量reward、带噪状态、reference及fake/reward速度场

输出：奖励倾斜目标场和4步student更新

依赖：额外场网络/EMA；统一噪声schedule；多样性与独立质量评价

## 证据与边界

SD3.5/Sana、4NFE；OCR .425→.925，低于TDM-R1 .946但LPIPS .5892好于.5389，显示多样性折衷。与先NFT再DMD相近reward-stage算力下5/6指标更高，但CLIPScore .29208低于.30776；两者rollout量1036800 vs218880，相同算力不同有效样本量。三generation seeds不是三训练种子。

理想reward-tilt推导需旧场等于当前student真实场、总体最优及局部固定target；实践EMA代理不满足，不能保证单调奖励或全局收敛。奖励模型可被利用，无独立人评证明；成本表的RISE从DMD warmup后计，不能当全训练总成本。

[[研究前沿/模型自进化/01-论文原文与精读/RISE-DMD黑盒奖励转蒸馏场/精读|全文精读]]

## 效果证据和最小采用

SD3.5/Sana、4NFE；OCR .425→.925，低于TDM-R1 .946但LPIPS .5892好于.5389，显示多样性折衷。与先NFT再DMD相近reward-stage算力下5/6指标更高，但CLIPScore .29208低于.30776；两者rollout量1036800 vs218880，相同算力不同有效样本量。三generation seeds不是三训练种子。

定位：§4.2–4.5、表2–5及§6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：未运行：同总GPUh及同样本数各做一组比较两阶段奖励+蒸馏、样本加权FM与RISE；计warmup和场训练，封存独立人偏好/多样性/原任务指标。若训练reward升而独立质量下降则拒绝更新。

代码入口核验：本轮未核验作者公开实现及其可运行性；实验未运行。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/RISE-DMD黑盒奖励转蒸馏场-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/RISE-DMD黑盒奖励转蒸馏场/精读|完整精读与原文]]
