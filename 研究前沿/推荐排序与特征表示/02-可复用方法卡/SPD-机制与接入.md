---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2609.01807"
module_id: "spd-method"
local_validation: "未运行"
---

# SPD：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/SPD/精读|SPD: Single Pass Decoding for Generative Reranking]]（v3）。从一次prefill的候选向量预测item×position矩阵，经Sinkhorn训练、Hungarian推断输出合法排列，并用同教师AR student分离蒸馏与解码贡献。

## 输入、输出与采用边界

- 输入：用户/查询上下文、同一候选slate的文本；训练标签为离线教师排列，公开数据教师缺失的尾项按输入序补齐，top-K版本只监督可靠头部。。
- 输出：N个候选的一一对应位置排列；矩形K<N版本先选K个不同候选，其余按最佳位置分数排序。。
- 耦合依赖：0.6B decoder backbone的末描述token读出、LoRA r64、两层候选间自注意力head、N×K位置分数、训练Sinkhorn和CPU LAPJV；需要离线teacher标签与其完整性审计。速度受prefill文本长度和候选数限制。
- 接入位置：固定候选集合的结构化非自回归重排

## 计算与训练机制

decoder一次读完整prompt，每候选取描述末token隐藏态；两层双向候选self-attention补足候选间比较，线性投影产生位置亲和矩阵M。训练用Sinkhorn近似双随机分配与教师permutation CE；推断绕过Sinkhorn，Hungarian最大权一一匹配保证无重复/遗漏。合法排列只保证格式，不保证相关性。

教师离线生成一次标签，student不依赖自身生成前缀，因而无需自回归rollout。LoRA让backbone吸收排序监督，冻结backbone的线性/attention head明显更弱。关键不是“匹配算法复杂度为常数”：forward次数为常数，prefill仍随输入增长、匹配最坏O(N³)。当教师只可靠给前K项，矩形head避免学习补齐的伪尾序。

## 效果证据和最小采用

§5表1–4：内部同0.6B教师无推理88ms、SPD28ms，解码速度3.1倍；相对带推理1807ms的64倍还含去推理。公开同teacher/LoRA/数据/steps的AR student质量相近但慢14–41倍。MS MARCO C50完整SPD AUC .709/R1 .074，top10 .793/.136，教师 .737/.182；N=100全head跌到.511，top10恢复.814，原因是教师约84%尾序为输入补齐。

定位：§§3–5；表1–4、7；§5.4/5.8/5.9；附录B–H。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：优先读其同教师AR student与score+sort对照：它把质量来源、合法输出和解码速度分开。首验在同候选、同教师标签、同backbone/LoRA及训练步数下比AR、标量排序和位置分配，评价top1/NDCG、排列一致性、候选顺序敏感、有效完整率及P50/P99。若差异只来自伪尾标签或模型规模，不能归为结构化解码收益。

代码入口核验：核心全文未列可核作者代码仓库；论文给出结构与多组控制，未执行复现。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/SPD-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/SPD/精读|完整精读与原文]]
