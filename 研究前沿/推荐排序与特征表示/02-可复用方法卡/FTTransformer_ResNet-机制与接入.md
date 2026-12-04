---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2106.11959"
module_id: "fttransformer_resnet-method"
local_validation: "未运行"
---

# FTTransformer_ResNet：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/FTTransformer_ResNet/精读|Revisiting Deep Learning Models for Tabular Data]]（v5）。把每个数值字段映射成独立 token，并用充分调参的 ResNet 校正弱 MLP 基线；归一化、数值编码和特征交叉应分开比较。

## 输入、输出与采用边界

- 输入：经训练集拟合预处理的数值标量、类别字段及监督标签。
- 输出：字段 token 交互后的分类/回归预测。
- 耦合依赖：字段专属数值投影与偏置；[CLS]聚合、PreNorm设置；编码、预处理与主干需独立对照
- 接入位置：结构化排序主干与字段交叉选型

## 计算与训练机制

数值字段 $x_j$ 经字段特定参数变为 $t_j=b_j+x_jw_j$；类别字段使用 lookup embedding 加字段偏置。数值编码把一个标量变成一个向量，字段身份保存在 $w_j,b_j$；分位数归一化则是进入网络前的标量坐标变换，两者不是同一层。特征 token 加上 [CLS] 后进入 PreNorm Transformer，最终 [CLS] 经归一化、激活、线性层输出预测。论文移除了第一层最开始的 normalization，不能忽略这项优化设置。

ResNet 以带 BatchNorm、ReLU、dropout 的两层变换构成残差块，作为比普通 MLP 更强的基线。FT-Transformer 的 Attention 用当前样本的 Q/K 决定字段间权重；DCNv2 的矩阵交叉则是学习静态交叉系数并乘上输入，算子不同。论文不能证明 Attention 在所有排序任务都应替代 CrossNet。

特征数量决定自注意力开销。若下游仍需 MLP，FT 可替换字段交互层或形成旁路；两种是本地架构假设，非论文验证过的通用接法。

## 效果证据和最小采用

§§3–5、表 2/5。11 个公开数据集，各 DL 模型使用相同切分与预处理，默认分位数变换，部分数据用标准化或原始值；Optuna 调参后通常 15 个种子。表 2 平均名次 FT 1.8、ResNet 3.3、MLP 4.8、DCN2 4.7。California RMSE 分别为 .459、.486、.499、.484；但 Year 上 ResNet 8.846 略优于 FT 8.855，不能写成全数据集领先。

表 5 的 tokenizer 偏置消融在 California 为 .470→.459，Covertype 准确率 .964→.970，说明字段编码设计也贡献收益。FT 相对 AutoInt 的结构差异不止一个，不能把全部增益归给自注意力。合成树目标/MLP 目标混合实验说明归纳偏置随目标结构变化，但不是业务上自动识别选型的算法。

定位：§§3–5；表2、表5；合成树/MLP混合实验。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定时间切分、特征集合与标签，先锁定同一数值预处理和 token 编码，对比 MLP、ResNet、DCNv2、FT；再在固定主干内换标量/线性 token/非线性数值编码。将参数量、训练 FLOPs、调参次数、服务 P50/P99 各列一栏。按稀疏实体、数值尾部和时间漂移切片看 LogLoss/AUC/校准，不能把字段编码收益归到 Attention。

代码入口核验：作者仓库 https://github.com/yandex-research/tabular-dl-revisiting-models 的 README 已下载核验；代码未运行。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/FTTransformer_ResNet-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/FTTransformer_ResNet/精读|完整精读与原文]]
