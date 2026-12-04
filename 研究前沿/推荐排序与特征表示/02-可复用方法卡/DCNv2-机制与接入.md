---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2008.13535"
module_id: "dcnv2-method"
local_validation: "未运行"
---

# DCNv2：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/DCNv2/精读|DCN V2: Improved Deep & Cross Network and Practical Lessons for Web-scale Learning to Rank Systems]]（v2）。全矩阵显式交叉、低秩混合和深层 MLP 的串并联给出工业可行结构；收益需与等容量 MLP 分开归因。

## 输入、输出与采用边界

- 输入：拼接后的类别embedding和连续字段向量x0。
- 输出：显式交叉表示及分类排序分数。
- 耦合依赖：交叉深度、矩阵秩/专家数；与MLP串并联接法；同输入同容量比较
- 接入位置：现有MLP主干的交叉模块、旁路或替换候选

## 计算与训练机制

把类别 embedding 与处理过的连续特征拼成 $x_0$。交叉层为

$$x_{l+1}=x_0\odot(W_lx_l+b_l)+x_l.$$

原始 DCN 的交叉权重结构受限，V2 使用完整矩阵；不加内部非线性的纯交叉网络，L 层包含最高 L+1 次显式多项式作用。低秩 $W\approx UV^T$ 降低参数，Mix 以门控混合多个低秩专家，还可加入非线性；此时不能照搬纯多项式次数结论。

论文比较 CrossNet 后接深 MLP 的 stacked 结构，以及 CrossNet 与 MLP 并行后拼接的 parallel 结构。保留 MLP 可承接未被显式低阶交叉覆盖的模式，但并无必须保留的定理；CrossNet 单独替换 DNN 也应按容量公平比较。Attention 的 QK 权重依赖当前样本，CrossNet 的 W 是训练出的静态参数再乘输入，两者不是等价命名。

## 效果证据和最小采用

§7 表 5–7：Criteo 上 DNN LogLoss/AUC 为 .4421/.8098，DCNv2 .4406/.8115，DCN-Mix .4408/.8112；参数分别 3.2M/3.5M/2.4M，FLOPs 6.3M/7.0M/4.8M，报告 5 个种子。等参数表 7 也给出 CrossNet 相对 DNN 的优势，如 0.79M 参数 .4424 对 .4427。Criteo 更偏 stacked，MovieLens 更偏 parallel，接法有数据依赖。

§8 Google 生产案例在数千亿样本上相对已有 MLP 报告 AUCLoss=1−AUC 的相对改善 .6%，不是 AUC 绝对上升 .6 个百分点。等规模两层 ReLU 的 AUCLoss 改善 .15%，两层 Cross 为 .45%；在线关键指标只作定性说明，没有给可复用的精确提升或 P99。

定位：§§3–4、7–8；表5–8。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在固定嵌入、标签和预算下并列：调优 MLP、1/2 层 Cross+MLP 串联、Cross/MLP 并联、等参数纯 Cross 替代；再做同输入 FT Attention 对照。低秩实验单独扫秩，不与换编码混做。评估 LogLoss/AUC/校准、长尾切片、模型体积、CPU/GPU P99。收益若只来自增加参数或编码变化，不归因给交叉算子。

代码入口核验：全文给出方法与实践；本轮未确认作者官方可运行实现。DeepCTR 等第三方链接不能冒充作者复现。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/DCNv2-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/DCNv2/精读|完整精读与原文]]
