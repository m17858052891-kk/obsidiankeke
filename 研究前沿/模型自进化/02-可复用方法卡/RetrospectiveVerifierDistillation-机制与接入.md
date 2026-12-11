---
type: "方法卡"
status: "待验证"
created: 2026-12-10
paper_id: "arxiv:2612.12902"
module_id: "module:RetrospectiveVerifierDistillation:mechanism"
local_validation: "未运行"
---

# RetrospectiveVerifierDistillation：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/RetrospectiveVerifierDistillation/精读|When Solver Progress Outruns Selection in Self-Evolving Agents]]（v1）。冻结生成候选池，用任务完成后的可审计证据训练只看决策前信息的池内排序验证器。

## 输入、输出与采用边界

- 输入：冻结候选池、承诺前可见信息、事后可审计结果。
- 输出：池内偏好、带弃权的证据及验证器checkpoint。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：模型自迭代的选模与验证器升级；也可借鉴到候选排序，但需真实模型离线/后续窗口证据。

## 计算与训练机制

coverage表示池中至少一个正确候选，realized accuracy表示选择结果正确，两者差为可回收选择空间。RVD固定solver与已保存池，事后执行全部候选，以预先定义证据政策Φ对具体主张给1/0/弃权；模糊、未覆盖或冲突不硬标。仅同池正负候选形成偏好，去重后最小化−logσ(v(τ+)−v(τ−))。验证器输入仅任务及承诺前轨迹，事后证据只作标签。每次更新用全新40任务gate切片，配对bootstrap改进下界为正才接纳；终测池从未反馈给更新。

采用边界：要求候选池确有漏选优解且事后证据足够准确和可迁移；业务离线候选没有可执行真值时不能照搬claim标签。每轮独立gate有成本，局部bootstrap门槛不自动提供无限次总体错误控制。

最小采用单元以首验的机制组合为准；未核独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

AppWorld十轮solver演化coverage39.0→57.6、实际准确30.3→33.8，缺口8.7→23.8pp。表2相同冻结池上RVD比pairwise prompted selector提升AppWorld4.7pp、LiveCodeBench4.1pp，经Holm校正显著；SWE-bench仅0.8pp未标显著。证据标签人工审计精度95.5/96.8/91.4%，并非绝对真值。开发条件图导出的选路规则在9个计算预算格中选对8次，属于有限范围初步验证。

定位：Solver Progress章节；RVD式4、表1证据契约；表2及边界分析。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先冻结历史候选池，以独立后续窗口定义最佳可用候选，测oracle与实际选模差距；同池比较现有规则与证据排序，严格隔离事后特征。若无明显选择空间、标签不足或跨时间不转移，则继续改模型生成而非训练选模器。 数据与预算待确认；本地未运行。

代码入口核验：本次未确认该论文官方可用实现；原文引用的基线/数据仓库不等于作者已开源，未执行代码。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/RetrospectiveVerifierDistillation-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/RetrospectiveVerifierDistillation/精读|完整精读与原文]]
