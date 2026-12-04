---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.40223"
local_validation: "未运行"
---

# LabelShiftSupport：机制与接入

来源：[[研究前沿/面向决策的履约建模/01-论文原文与精读/LabelShiftSupport/精读|Certify Before Recalibrating: Exact Support Tests for Label-Shift EM in Rare Web Streams]]（v1）。一次批扫描诊断标签漂移EM是否支持事件率下限，分开个体排序与总体发生率。

## 输入、输出与采用边界

- 输入：见机制正文。
- 输出：见机制正文。
- 耦合依赖：需逐项核实数据与实现依赖。
- 接入位置：潜在迁移方向见下文；具体接入模型待确认。

## 计算与训练机制

- 接点：已有二分类概率、源基准率、未成熟新批分数 → EM 零塌缩/下限支持诊断。完整模型不必改变。
- 输出：C(t)、mean(X)、对源先验的敏感性、似然最优位置；这些是诊断值，不是新的真实完单率证明。
- 成本：固定 t 的二分类检验为一遍 O(n)，可归约成批统计；无需跑完 EM。源先验误差、分数接近 1 的数值稳定性、流内相关性仍须评估。
- 代码：作者链接 [fbcert](https://github.com/MaxwellNi/fbcert)。本轮 GitHub API 树已核 binary/multiclass、复现实验、测试、README；commit 928eca1701b013d9af6c13909f4f95fa761585d9。网页缓存曾仅显示 LICENSE，已用直接官方 API 消除这一误判。代码未执行。

## 效果证据和最小采用

3流30周期60个估计；17个严重低估均为零边界；通过支持仍有688%高估，不能把证书当准确性保证。

定位：§2命题2.1/2.2；§5Table2；§7.5Table6；§8。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定模型、源先验口径与已成熟标签快照，比较原分数均值、EM、始终历史锚、支持检验门控；看成熟后总量误差/log loss/Brier。若C(t)>0仍不优于锚则不能据此启用EM；目标p(x|y)不变是另需验证的label-shift假设。

代码入口核验：作者fbcert仓库已核完整API目录及README，含binary/multiclass和实验测试；未运行。。未在本地运行。

[[研究前沿/面向决策的履约建模/03-实验假设与结果/LabelShiftSupport-首个验证|实验假设与失败判据]] · [[研究前沿/面向决策的履约建模/01-论文原文与精读/LabelShiftSupport/精读|完整精读与原文]]
