---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.41862"
local_validation: "未运行"
---

# sampler-replay：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/sampler-replay/精读|Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards]]（v1）。回放采样器隐状态、logits 和路由，让 RLVR 更新面向实际推理采样器。

## 输入、输出与采用边界

- 输入：sampler 轨迹、奖励、状态、logits/路由及参数版本。
- 输出：面向 sampler 的近似策略更新。
- 耦合依赖：双执行引擎；状态缓存；token 对齐；足量 RAM/磁盘
- 接入位置：已有 RLVR 系统的训练推理失配

## 计算与训练机制

**最小采用：**只有已有 RLVR 双引擎训练时，先记录 sampled-token logprob、最终 hidden state 与量化设置，量化失配大小；再从 logits-only replay 开始，与 SC 做等价验证。输入输出仍是策略训练批；依赖可取到 sampler 状态、版本同步和正确 token 对齐。

**整包采用：**逐层状态流式缓存+路由 replay+ATW，涉及 sampler、trainer、存储和调度四方。作者仓库实际可读，保存了 configs、完整文件树、README 与 `verl/sampler_replay/replay.py`；只核验实现材料，未安装运行。

## 效果证据和最小采用

0.6B/4B/30B-A3B，量化、扰动和 staleness 场景、3 种子；logits-only 等价 Score Centering，隐藏状态和 ATW 另有消融。

定位：§3–6，Figs 2–8，Appendix A/B。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定小 RLVR 任务及量化 sampler，依次对比 SC、logits replay、hidden+logits，再单独加 ATW；测 sampler 保留集分数、崩塌率、I/O 和时间。若实际 sampler 不改善或 I/O 抵消收益，则留储备。

代码入口核验：作者链接实际可访问；已核对根目录、完整文件树和 README，未安装或运行。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/sampler-replay-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/sampler-replay/精读|完整精读与原文]]
