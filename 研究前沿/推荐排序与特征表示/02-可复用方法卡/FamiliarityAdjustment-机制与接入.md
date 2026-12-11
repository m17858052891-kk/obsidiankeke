---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2612.07549"
module_id: "module:FamiliarityAdjustment:mechanism"
local_validation: "未运行"
---

# FamiliarityAdjustment：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/FamiliarityAdjustment/精读|Familiarity-Aware Score Adjustment for Recommendation: An Empirical Study Across Five Tasks]]（v1）。以熟悉/新候选分组做分数校正，并分离分组专家的贡献。

## 输入、输出与采用边界

- 输入：打分前历史、候选可用性、原模型分数。
- 输出：校正的混合排序分数。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：预分单/等应答页的熟悉与新候选混排；通用序列输出层与组间校正。

## 计算与训练机制

冻结已有分数后，对熟悉候选加验证集选定偏置：s′=s+b·1_F。另一版本按组内softmax后混合p(i|x)=q_g softmax_g(s_i)，组为空则另一组全质量；分组专家只在目标所属组训练。不能把固定q_F与加偏置当成同一机制。

采用边界：表1B在测试后挑最佳配置，不能当无偏选模结果；KuaiRec增益包含checkpoint选择；93%归因含组间合并变化。组内排序不变不意味着概率校准，更非业务收益。熟悉度只用打分前历史，需保留可选候选集合。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【同架构对照】表1A三个seed全部改善：KuaiLive .32966→.34802；Twitch .57705→.58204；Yambda .07291→.09530；KuaiRec .03020→.03187但同时按评分规则选epoch。【边界】同LiveRec拆两专家降到.54457；KuaiLive共享CPR .36759/29.04M参数接近双编码器.36768/115.98M。

定位：§2–4、表1、§4.2–4.3、附录A.1。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定同一checkpoint、请求及完整候选，验证集拟合一个偏置，再比较组归一化和等参数分组头；测试不采样，报告总体及两组NDCG、LogLoss/校准、覆盖和P99。若收益仅靠测试挑配置或牺牲关键组则不采用。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/LiangChen-SJTU/familiarity-aware-recommendation)：已回读仓库标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/FamiliarityAdjustment-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/FamiliarityAdjustment/精读|完整精读与原文]]
