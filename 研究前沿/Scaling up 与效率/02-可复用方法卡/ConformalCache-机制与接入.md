---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2611.37574"
module_id: "conformalcache-method"
local_validation: "未运行"
---

# ConformalCache：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/ConformalCache/精读|Conformal Cache: Reliable Proxy-Discrepancy Caching for Fast Generative Inference]]（v1）。用完整轨迹校准oracle−proxy的有符号误差分位数，加到累计刷新判据，再在实际refresh处调miscoverage。

## 输入、输出与采用边界

- 输入：冻结TeaCache/DiCache proxy、100条无缓存完整生成校准轨迹、当前轻量特征变化与refresh端点输出。。
- 输出：每步误差上校正及是否复用cache的决策，refresh后更新下一段alpha。。
- 耦合依赖：扩散/flow模型完整校准成本、固定采样步与数据分布；按timestep跨prompt交换性；alpha∈[.05,.5]、η=.2；δ为匹配速度重新调整。
- 接入位置：扩散推理缓存代理误差的分位校准

## 计算与训练机制

每时间步收集s=oracle相邻输出差−proxy，用N+1并补∞的分位数做单侧校正，再累计g+q超过δ即刷新。取signed而非abs重点抑制低估；q也可为负，所以‘加校正必然更保守’并非普遍数学事实。

刷新时用两个anchor输出端点差D判断v=1[D>δ]，alpha←clip(alpha+.2(.05−v))：不违规加.01，违规减.19。这个端点差不是段内相邻差总和，可能抵消。固定alpha、同无缓存分布的逐timestep边际覆盖不自动约束adaptive cache改变后的轨迹，也不是轨迹级风险保证。

## 效果证据和最小采用

§4表2–3：Wan1.3B同46s/2.07倍，TeaCache δ.08 VMBench59.77对CCache δ.13 60.32；同δ.13固定alpha为55s且60.32，adaptive恢复速度。14B872/874s质量64.97→67.29；表5异域100prompt校准61.18对同域61.20，但只经验迁移。

定位：§3式4–14及Remark；§4表1–6；附录B。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：储备proxy误差单侧校准及保证边界。首验同实际刷新率比较固定margin、逐步分位数与adaptive，独立校准/测试并测缓存轨迹上的真实累计误差和输出质量；若只在无缓存校准分布有覆盖，应登记为经验控制，不宣传风险保证。

代码入口核验：全文给出固定/自适应校准公式和参数；未运行复现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/ConformalCache-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/ConformalCache/精读|完整精读与原文]]
