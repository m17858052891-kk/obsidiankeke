---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01219"
module_id: "sdq-method"
local_validation: "未运行"
---

# SDQ：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/SDQ/精读|Structure Diffusion Quantization: Learning Stable Coarse-to-Fine Semantic IDs for Generative Recommendation]]（v1）。先在图上平滑残差再量化，随后反向恢复并扣除重构；按层递减扩散时间，主动安排粗到细结构，并把码本更新扩大到图邻域。

## 输入、输出与采用边界

- 输入：物品标题/类别/品牌的sentence-T5向量，以及只由训练序列相邻物品构建的双向共现图、自环；VAE训练还需要用户mini-batch诱导子图。。
- 输出：每物品K级离散SID及码本，随后同一6层4头T5从历史SID生成下一物品；输出HR/NDCG及码稳定性/Dirichlet能量诊断。。
- 耦合依赖：依赖共现图与图归一化、前后向ODE求解器和量化器；DOPRI5主配置。训练可子图，主结果SID生成仍用全图；下游T5、beam20与末层Sinkhorn保持一致。冷物品/图更新会影响码接口，需单独控制迁移。
- 接入位置：生成式推荐的语义ID tokenizer与稳定性

## 计算与训练机制

普通RQ在每层对原残差找最近码字。SDQ在第k层先用exp(−tL)平滑残差，t=K−k，量化后用反向exp(+tL)恢复至原空间，再从残差扣掉。这是确定性图热扩散，不是噪声生成模型。早层更强平滑，优先编码邻居共享成分；末层t=0。图为空L=0时退化为RQ。

SDQ-KMeans每层对平滑残差聚类；SDQ-VAE在MLP编码器/解码器之间插入该算子。其量化loss把每一层累计恢复后的部分重构拉近X，不只是独立残差/码字距离；图传播使码字接收不止直接分配物品的梯度。DUR只数非零code-item系数，不等于监督质量或无条件更低方差；理论固定了nearest assignments和solver steps。训练用mini-batch历史诱导子图降低成本，码生成用全图。

## 效果证据和最小采用

§4表1–4：同T5、5seed下Beauty HR10 RQ-VAE6.68±.21→SDQ+原loss7.30±.31→完整7.54±.26；N10 3.71→4.05→4.19，分开支持算子与loss贡献。去反向恢复N10降至3.68。Toys SASRec HR10 7.48优于SDQ-VAE7.18，不能称全面超越传统模型。表8 Beauty tokenizer耗时1960.6→1333.3秒，下游T5另4432.7秒；不是总训练100倍加速。

定位：§§2–4；式3–7；表1–4、8–9；图5–8；附录A.2/A.3、B/C/D。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：优先读其同骨干、原loss/新loss及去反向恢复的交叉对照，并复用对初始化/检查点敏感性的审计方法。首验固定输入向量、训练共现图、码本规模和下游T5，比较RQ、图平滑+RQ、完整SDQ；再正交换loss，报告多seed、预先固定checkpoint、HR/NDCG与全链路构码成本。若收益仅来自额外共现信息或更精细选checkpoint，就不归因扩散量化。

代码入口核验：正文作者入口 https://github.com/MTandHJ/SDQ；本轮未运行实现。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/SDQ-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/SDQ/精读|完整精读与原文]]
