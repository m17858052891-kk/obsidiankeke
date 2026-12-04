---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2203.05556"
module_id: "numericalembeddings-method"
local_validation: "未运行"
---

# NumericalEmbeddings：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/NumericalEmbeddings/精读|On Embeddings for Numerical Features in Tabular Deep Learning]]（v4）。在固定主干中比较分段线性与周期数值嵌入，直接检验输入表示是否改善有限网络的可学习性。

## 输入、输出与采用边界

- 输入：连续字段、训练集分桶边界或训练标签；固定监督主干。
- 输出：每个数值字段的分段/周期向量及后续预测。
- 耦合依赖：训练期边界/频率初始化；监督分桶严格训练内拟合；计入新增容量和调参预算
- 接入位置：数值价格、统计量等连续字段编码的通用研究，不确认任何本地字段已接入

## 计算与训练机制

每个数值字段分别学习 $f_j:\mathbb R\to\mathbb R^d$，字段间不共享编码参数。PLE 用训练集分位数，或训练标签引导的单字段树形成分桶边界；编码是累积分段线性值：当前桶线性插值、过去桶为 1、未来桶为 0。最外侧是可外推的端点段，不能误写成强制裁剪到 [0,1]。后接字段特定 Linear 可得到同维 token。

周期编码使用 $[\sin(2\pi c_rx),\cos(2\pi c_rx)]_r$，频率可训练，初始化尺度需调参；PLR 再加线性层和激活。单纯 Linear 数值嵌入放在 MLP 前可以代数合并进第一层，函数类未必增大，但优化参数化改变；带非线性的 PLR/PLE 则提供分段或周期基函数。

归一化调整尺度/分布，嵌入提供可学习表示，后续 MLP、CrossNet 或 Attention 负责组合。三者需要分别归因。

## 效果证据和最小采用

§§3–5、表 3–5，11 个公开数据集，多种固定主干、15 个种子。表 3 California 的 MLP/MLP-L/MLP-LR RMSE 为 .495/.475/.471；表 4 MLP-T-LR 达 .439，Adult 准确率 .854→.868，但 Microsoft .747 未变。Transformer-L 的 California .465→T-LR .442，也有数据集退化。表 5 周期 PLR 在 MLP 上使 GE .632→.674、Adult .854→.870。结论是编码有条件地改变可学习性，非任何编码处处获益。

定位：§§3–5；表3–5；PLE端点定义。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定现有 MLP 或 DCNv2，比较标准化标量、分位数 PLE、周期 PLR；每种调参预算相同，记录新增参数/延迟。边界只拟合训练窗口，验证窗和测试窗固定复用。评估整体与数值极端值、缺失值、漂移切片的 LogLoss/校准；补一个等参数宽 MLP 区分额外容量和编码结构。

代码入口核验：作者仓库 https://github.com/yandex-research/tabular-dl-num-embeddings README 已下载核验；本轮未运行。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/NumericalEmbeddings-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/NumericalEmbeddings/精读|完整精读与原文]]
