---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2606.03928"
module_id: "module:VaSE:mechanism"
local_validation: "未运行"
---

# VaSE：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/VaSE/精读|Value-Aware Stochastic KV Cache Eviction for Reasoning Models]]（v2）。KV保留不仅看注意力，还保护大幅值value并随机保留多样历史。

## 输入、输出与采用边界

- 输入：历史KV、注意力与value幅度。
- 输出：受预算约束的保留集合。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：长序列压缩/缓存与关键稀疏历史保留。

## 计算与训练机制

先按value range保留Nv和近期buffer，其余按注意力概率抽样替代硬TopK；另一版本对低秩草图重采样。反复保留的随机性维持小概率历史生存，但永久丢弃仍不可逆。

采用边界：质量和吞吐来自不同配置，应分列；固定cache预算、多seed和采样方差不可省。推理长输出≠已有长行为编码，迁移未验证。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【分量消融】Qwen3-4B GSM8K只改TopK→抽样64.3→70.9%；不抽样时加value保留16→256，73.3→80.5%。【成本】A100/14B、batch16、256prompt、16K输出、2Kcache下411对133tokens/s，无PagedAttention。

定位：§3.2、§4.1图3、§5图7。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定骨干/cache预算对比TopK、随机、value保护及组合，报告质量/长尾、随机方差、真实端到端时延；重要行为漏保或不省时即否决。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/terarachang/VaSE)：已回读仓库标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/VaSE-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/VaSE/精读|完整精读与原文]]
