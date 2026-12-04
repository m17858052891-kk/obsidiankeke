---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01649"
module_id: "cbdpo-method"
local_validation: "未运行"
---

# CBDPO：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/CBDPO/精读|Aligning Where It Matters: Critical-Branch Preference Optimization for LLM-based Generative Recommendation]]（v1）。将DPO的偏好margin限定在正负SID首次分岔位置，减少后缀导致的梯度与尺度干扰，并用正样本NTP维持概率/熵。

## 输入、输出与采用边界

- 输入：历史SID序列（最多20项）、chosen/rejected物品SID与负反馈构造规则、冻结reference策略；Qwen还需物品语义→SID及逆向warm-up。。
- 输出：经trie约束beam生成的下一高价值物品；训练诊断为首次分岔margin、chosen概率、token entropy和分层teacher-forced命中率。。
- 耦合依赖：固定RQ-VAE/BGE语义编码；Qwen3-1.7B加新SID embeddings及LoRA r16，或26.31M TIGER。负例需曝光/点击/弱反馈与时间信息，按首分岔层分层采样；β、NTP权重、reference有无共同影响结果。
- 接入位置：生成式推荐偏好训练的首分岔监督

## 计算与训练机制

共享前缀位置的正负log-ratio相消；整路径DPO剩下首次分岔margin m_t和后缀margin之和。共享参数下更新m_t会包含与后缀梯度的内积，可能反向，同时后缀大margin会使sigmoid权重饱和。CB-DPO只对m_t做-log sigmoid(βm_t)，另加chosen全路径NTP，按t=0/1保持batch比例。

Qwen先做Context2SID，再混合SID2Context与Context2SID，最后做历史→下一高价值反馈。KuaiRec正例watch ratio>1，负例<=.8且优先较高观看；首层分岔限制3分钟内，次层允许前2小时。KuaiRand首层配对同曝光时点，次层用前2小时；clicked但无强正反馈优先作负例。不同分岔层不仅难度不同，也对应不同时间约束。

## 效果证据和最小采用

§4表1–2及附录C：KuaiRand Qwen Hit10原表数值.1411→.1637（相对+16.02%），DPO为.1355；TIGER .0988→.1214。KuaiRec Qwen Hit10反为.05666→.05655，N10 .03147→.03168，增益很小且未报区间。图5无NTP时chosen分数与熵塌缩，说明首次分岔优化本身不够。

定位：§§2–4；式2–5；表1–4；图2–5；附录B/C。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：值得核查的是“对准真正改变路径的局部决策”的训练接口。首验固定tokenizer、warm-up、正负样本和NTP权重，比较整路径DPO、首次分岔DPO与同梯度尺度/实际KL步长的重加权对照；观察分岔margin、chosen概率、自由生成Recall/NDCG及熵。若仅margin上升而推荐不变或熵塌缩，就否定局部目标足以改善全局排序。

代码入口核验：核心全文无独立作者实现链接；未运行代码或复证全部附录推导。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/CBDPO-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/CBDPO/精读|完整精读与原文]]
