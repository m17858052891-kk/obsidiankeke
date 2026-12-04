---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.38977"
local_validation: "未运行"
---

# recursive-self-training-objectives：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/recursive-self-training-objectives/精读|Success Can Still Fail: Objective Choice in Recursive Self-Training]]（v1）。在成功样本自训练闭环中，分开目标函数、数据缓冲与持续采样能力。

## 输入、输出与采用边界

- 输入：固定基座、成功缓冲、rehearsal、目标函数。
- 输出：新 checkpoint、采集能力和缓冲可学习性。
- 耦合依赖：可靠成功标准；同数据重训；训练预算一致；独立保留集
- 接入位置：自训练目标与数据质量的归因诊断

## 计算与训练机制

**最小采用：**先加“同一数据缓冲、不同目标重训”诊断，输出 checkpoint 表现、采样成功率和缓冲可学习性三套指标。依赖固定基座、成功判据、数据来源版本和可重复训练。

**整包采用：**成功采样→滑动缓冲→重训→再采样的递归系统，加入加权与 anchoring。对推荐中伪标签或选择性反馈，可借鉴目标/数据分离实验；不能直接把 token 概率权重视为无偏业务样本权重，且成功筛选会改变训练分布。

## 效果证据和最小采用

单一文件清理任务、三起始数据集：ASFT 完成十轮并达到 92.3%；同 round-6 DFT 缓冲换 ASFT 为 66.8%，原 DFT checkpoint 22.2%。

定位：§3.1–3.3 Proposition 1，§4，Figures 3–5，Appendix A.1，limitations。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定基座、初始缓冲和训练预算，对 SFT/DFT×有无基座 KL 做 2×2 对照；测保留集成功率、下一轮采集量与成本，并在弱 checkpoint 的同缓冲交叉重训。若收益由预算/rehearsal差异解释，则不归因目标。

代码入口核验：原文未提供本方法的作者代码入口；未据此断言全网不存在代码。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/recursive-self-training-objectives-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/recursive-self-training-objectives/精读|完整精读与原文]]
