---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2605.23198"
module_id: "module:SemiPrune:mechanism"
local_validation: "未运行"
---

# SemiPrune：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/SemiPrune/精读|Label-Efficient Dataset Pruning via Semi-Supervised Pseudo-Labeling]]（v2）。少量目标域标签先训练伪标签器，再用独立训练动力学挑选数据子集。

## 输入、输出与采用边界

- 输入：小随机标注集、未标注池、弱强增广。
- 输出：伪标签动力学评分与coreset。
- 耦合依赖：初始标签类别覆盖、增广保标签、标注成本与训练成本同时核算。
- 接入位置：训练样本清洗/筛选、模型自进化的数据预算。

## 计算与训练机制

FixMatch伪标全池；另起评分模型记录epoch概率。AUM取伪标签概率与最大其他类差的平均，双端剪；DUAL=(1-均概率)*std^gamma，按剪枝率调Beta更偏易例。用伪标签验证调选择超参，最终子集训练。

采用边界：额外SSL、评分器和子集搜索可能抵消省时；验证也用伪标签有自确认偏差。不同剪枝法优势不同，不能用二选一最优描述单一方法必胜。

## 效果证据和最小采用

【评分匹配】Food101剪50% SSLconfidence73.4、SemiAUM73.9；CIFAR100-C50%65.4→70.0；长尾30%SemiAUM反降55.5→50.4，SemiDUAL58.3。【完整成本】Food50% ELFS-DINO28h57m73.3%，SemiAUM41h21m73.9%，不保证省算力。

定位：§3、表6、附录E表23–24。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同初始标签/总训练预算比较随机、教师confidence、动力学与完整池；统计真实留出标签、长尾覆盖、总GPU时和重复迭代摊销。预算待确认，未运行。

代码入口核验：未完成官方代码逐文件核验。 原文代码线索：https://github.com/cyseul/SemiPrune；https://github.com/abhinavagarwalla/swav-cifar10；https://github.com/facebookresearch/swav；https://github.com/microsoft/Semi-supervised-learning.git。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/SemiPrune-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SemiPrune/精读|完整精读与原文]]
