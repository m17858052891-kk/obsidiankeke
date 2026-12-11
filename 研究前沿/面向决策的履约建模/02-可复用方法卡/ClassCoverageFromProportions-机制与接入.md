---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.06183"
module_id: "module:ClassCoverageFromProportions:mechanism"
local_validation: "未运行"
---

# ClassCoverageFromProportions：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/ClassCoverageFromProportions/精读|Class-Conditional Coverage from Label Proportions: PAC Calibration without Instance Labels]]（v1）。只用组内类别比例反演各类覆盖曲线，并用有效样本量选择安全阈值。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：聚合反馈/标签不全条件下的履约风险校准储备。

## 计算与训练机制

G=sum N_b p_b p_bᵀ，权重G^-1 p_b反演各阈值成员计数；n_eff,k=1/(G^-1)kk，Hoeffding slack=sqrt(log(K/delta)/(2n_eff))。在独立固定阈值网格从大到小扫描，首次未认证即停，不能跳过失败点。

采用边界：聚合组不能自行验证类内分布恒定和独立；n_eff不足集合接近全类。方差自适应界只证明fixed-count版本；不是逐人条件覆盖，也不处理任意城市分布漂移。

## 效果证据和最小采用

【理论/经验】在类内分布恒定、条件独立、比例为真实计数且G满秩下，全部类覆盖≥1−alpha以概率1−delta成立。CIFAR n_eff≈830集合1.45 vs有标签PAC1.32；换地点后73%重复未达覆盖，与有标签74%同样失效。

定位：§3–4、§8.2、§9、定理1。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先用有逐条标签数据模拟只见分组比例，验证G条件数/n_eff与跨组同分布；对照逐条标签PAC与伪标签，按时间/地域测覆盖和集合大小，假设不成立时不发布覆盖保证。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/ClassCoverageFromProportions-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/ClassCoverageFromProportions/精读|完整精读与原文]]
