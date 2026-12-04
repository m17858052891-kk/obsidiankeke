---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01761"
module_id: "basis-method"
local_validation: "未运行"
---

# BASIS：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/BASIS/精读|BASIS: Bridging Hard and Soft Semantic IDs for Graph-based Recommendation]]（v1）。KG监督训练RQ语义码后，将一份码本冻结为图节点锚点，另一份软分配码本随推荐训练，分开稳定语义传递和目标适应。

## 输入、输出与采用边界

- 输入：隐式用户—物品交互、带类型KG三元组、固定物品content向量；预训练RQ-VAE编码器及三层码本。。
- 输出：用户/物品向量内积排序分数；中间为level-2硬码图边、冻结code实体向量和可适应SoftSID残差。。
- 耦合依赖：需要内容表示与KG共享尾实体证据；先单独预训练RQ-VAE，再训练KGCL/KGIN/KGRec。主配置只适应codebook，encoder/decoder和另一份anchor冻结；全目录SoftSID刷新成本O(NdΣK)，非零额外服务成本。
- 接入位置：内容语义ID与协同推荐表示的耦合

## 计算与训练机制

RQ-VAE先用重构与量化损失，叠加共享KG尾实体的逐层cosine一致性、batch内多正例图对齐。随后把选中层的hard SID转换为typed item→code实体边，主配置只用第2层（0起编号），每物品恰一条新边。code实体复制预训练码向量并冻结，经关系感知传播生成h_KG。

另一份独立码本按残差到各码字的负平方距离softmax产生SoftSID，每层减去软重构后继续。投影后以γ残差加到h_KG，再接原KG backbone的交互图传播与BPR/对比目标。温度退火、残差权重和码本学习率比由验证集选；MIND只用第2层，Alibaba允许softmax层权重。原推荐loss不改，主配置辅助RQ/path/graph训练项权重为0。

## 效果证据和最小采用

§5表2–5：MIND KGCL R20 .0282→.0729；冻结anchor无SoftSID为.0614，去anchor和SoftSID为.0292，去hard图为.0409。Alibaba .0897→.0930。MIND尾部R20完整.0020，低于仅anchor .0027，而头部.1228高于.1036；总收益并不等于长尾收益。KGRec-Sound全局最优仍AdaMCL .0926，BASIS-KGIN .0902。

定位：§§3–5；式1–15；表1–5；图2–3。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：方法价值是将稳定语义先验与目标适应拆成两份参数，并有hard-only、soft-only及level对照。首验先让所有方案用同一content/KG和同一骨干，比较直接内容残差、固定码锚、可适应码、双副本；检查整体与长尾Recall/NDCG、漂移及全目录刷新开销。若收益仅由新增content或头部提升驱动，则不推广“双通路普适更好”。

代码入口核验：核心正文未提供可核作者完整代码链接；不能将所引KGCL/KGIN/KGRec代码当BASIS实现。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/BASIS-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/BASIS/精读|完整精读与原文]]
