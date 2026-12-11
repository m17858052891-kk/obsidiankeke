---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2505.15548"
module_id: "module:AttentionLogitExplosion:mechanism"
local_validation: "未运行"
---

# AttentionLogitExplosion：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/AttentionLogitExplosion/精读|Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training]]（v3）。用合成局部依赖与语言实验检验长序列logit增大，并给出全局/局部头分工的结构干预。

## 输入、输出与采用边界

- 输入：密集局部依赖合成任务、长序列Transformer及精度配置。
- 输出：logit增长诊断与局部头结构对照。
- 耦合依赖：不能由QK低秩直接推出softmax输出低秩；论文正文也将该因果链定位为经验假设。
- 接入位置：司乘长行为序列的scaling稳定性排查。

## 计算与训练机制

固定局部依赖宽50，用V=I重构attention，按局部带内loss比较而非被大量零稀释的全局MSE；扫序列长度/head维度/FP32-BF16。用部分局部窗口头与全局头并存，直接分配局部计算容量。

采用边界：主张root cause强于现有证据；学习率、数据与架构依赖未穷尽。局部窗若删掉真实长程信息会损害任务，不能仅看稳定。

## 效果证据和最小采用

【受控实验】d25、n100/500/2500在相同局部误差时logit增大，提高d50缓和。语言d64 n512稳定、2k/8k BF16发散而FP32稳定。附录PG19 25k步QKnorm训练loss约3.16、FullLocal约2.77；是训练loss不是独立测试收益。

定位：§3、§4.2、§6及附录C。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定数据、token/参数和优化器，扫序列长、head宽、精度，再对照QKnorm及局部/全局头；同时记录logit/梯度/溢出、未来预测和远历史使用，预算待确认，未运行。

代码入口核验：未完成官方代码逐文件核验。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/AttentionLogitExplosion-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/AttentionLogitExplosion/精读|完整精读与原文]]
