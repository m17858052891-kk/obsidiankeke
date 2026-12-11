---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2602.19378"
module_id: "module:CATE-MNAR:mechanism"
local_validation: "未运行"
---

# CATE-MNAR：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/CATE-MNAR/精读|Identification and estimation of the conditional average treatment effect with nonignorable missing covariates, treatment, and outcome]]（v2）。在协变量、处理、结果都可非随机缺失时，仅识别CATE所需条件分布。

## 输入、输出与采用边界

- 输入：部分缺失X/T/Y和响应指标。
- 输出：条件效应及敏感性区间。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：缺失日志下uplift与反事实评估储备。

## 计算与训练机制

X/T先于Y，响应指标RX/RT给定X,T与Y独立；另分别排除RY对Y、T或X的一条依赖。第一种完整案例可识别条件结果；后两种以T或X作shadow变量解E[RY/π(W,Y)−1|W,Z,RX=RT=1]=0，需完备性，再估μ1(x)−μ0(x)。

采用边界：还需无未测混杂/正性；CATE识别不等于ATE，FX未知；完备性一般难检验；调参固定的NP区间未必针对原始CATE。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

20可识别模拟设计各1000次；表2正确参数模型偏差接近零。24中4设计因二元shadow/连续结果完备性失败排除；全样本分布模型错设可达21%偏差，条件法仍接近无偏。

定位：定理1–3、式1、表2及敏感性分析。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先画时序缺失图，再在已知真值遮蔽模拟比较CCA/MI/条件估计，逐项破坏排除假设做敏感性；若无shadow支持则只报告不识别边界。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/sushi133/CATE-MNAR)：已回读仓库标题与README确认论文对应及入口；未逐文件核验、未执行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/CATE-MNAR-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CATE-MNAR/精读|完整精读与原文]]
