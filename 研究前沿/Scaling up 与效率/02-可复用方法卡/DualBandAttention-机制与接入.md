---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01823"
module_id: "dualbandattention-method"
local_validation: "未运行"
---

# DualBandAttention：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/DualBandAttention/精读|Dual-Band Attention: Efficient LLM Inference With Lightweight Block Sparsity Estimation]]（v1）。每小patch用双带规则取样并折叠点积估计块重要度，以CSR压缩mask驱动FA2式跳块。

## 输入、输出与采用边界

- 输入：当前Q/K/V、patch/block大小及每head累计质量阈值。。
- 输出：输入依赖的块mask和稀疏attention输出；不做模型重训，不压缩KV值精度。。
- 耦合依赖：Bpatch8/16/32、block128、规则采样布局、Triton估计与CSR转换、FA2派生kernel；主精度实验使用XAttention MTP的head-specific阈值。
- 接入位置：长上下文预填充稀疏注意力块选择

## 计算与训练机制

每patch每行列各取两点，在规则移位约束下最大化对角覆盖。两行共享同一对key，利用分配律将四个采样点积化成(q1+q2)·(k1+k2)，采样和从2Bp次点积变Bp/2。再对平均raw logit做patch级softmax、聚成大块，按累计估计质量选块。

该折叠对选定raw dot-product之和是精确恒等式，但patch softmax不是原token softmax的无偏估计。CSR存被选块列号与行指针，kernel按倒序列号预取并跳过masked块；mask压缩、mask估计和注意力执行需分别计时。

## 效果证据和最小采用

§IV表III–IV：RULER平均DBA16 88.55、dense89.06、XAttn16 87.97；LongBench45.66对45.43，未报差异区间。A100 128K整体prefill2.07倍对XAttn2.05倍；H20为1.82倍对MInference2.20倍。128K因果mask估计部分反慢于XAttn（A100 .76–.85倍）。

定位：§III算法1–3、§IV；表I–V、图8–13。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备规则采样与kernel布局联合设计。首验固定被选块比例、同阈值来源与同硬件，拆采样估计/CSR/attention/完整prefill测时，同时比较真实attention质量和任务准确率；若只换kernel就解释收益，不能归给双带选择。

代码入口核验：正文算法与kernel执行细节可读；未运行代码或独立核仓库版本。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/DualBandAttention-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/DualBandAttention/精读|完整精读与原文]]
