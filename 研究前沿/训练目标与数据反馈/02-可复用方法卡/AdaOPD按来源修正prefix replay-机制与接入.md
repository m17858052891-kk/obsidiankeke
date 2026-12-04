---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.00078"
module_id: "module:AdaOPD按来源修正prefix replay:mechanism"
local_validation: "未运行"
---

# AdaOPD按来源修正prefix replay：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaOPD按来源修正prefix replay/精读|AdaOPD: Multi-Turn Adaptive On-Policy Distillation of LLM Agents with Prefix Replay]]（v1）。教师历史和当前学生token来自不同分布，因此历史采样与token监督用方向相反的似然比。

## 输入、输出与采用边界

- 输入：教师历史动作/观测及logprob、当前学生续写、固定replay池。
- 输出：重采样历史、token加权蒸馏loss、更新学生。
- 耦合依赖：同环境动力学；teacher可评分；概率缓存；长度分层审计
- 接入位置：离线回放蒸馏的分布校正与长短轨迹监督分配

## 计算与训练机制

教师历史和当前学生token来自不同分布，因此历史采样与token监督用方向相反的似然比。

## 机制

三分布KL投影得到几何混合；teacher历史按学生/teacher历史动作概率温度化重采样，当前学生action前缀按teacher/student比率加权reverseKL。权重截断且detach，当前token不决定自身权重，历史已通过采样加权不再重复乘。缓存teacher概率、周期重算student历史。

历史权重∝(dS/dT)^αh；当前前缀权重∝(pT(prefix)/pS(prefix))^αt，来源相反故比率方向不同。

## 接口

输入：教师历史动作/观测及logprob、当前学生续写、固定replay池

输出：重采样历史、token加权蒸馏loss、更新学生

依赖：同环境动力学；teacher可评分；概率缓存；长度分层审计

## 证据与边界

单Qwen30B-A3B→8B，100更新六数学工具任务均值58.7 vs同管线ReOPD57.4；5/6更好，截断率15.2→10.2%。含一次预评分，80步49.9GPUh验证60.3高于ReOPD100步60.7GPUh59.8。首turn占池50%却获70%采样，晚token平均权重.12 vs早期.74，实际强偏短轨迹。

无独立拆历史和token权重贡献的表，单模型场景且无多种子主结论。理论逐位置归一化常数实际未估，cached历史比率和clipping改变理想目标。相对传统OPD时间柱为外论文比率换算，不是本机直接测。

[[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaOPD按来源修正prefix replay/精读|全文精读]]

## 效果证据和最小采用

单Qwen30B-A3B→8B，100更新六数学工具任务均值58.7 vs同管线ReOPD57.4；5/6更好，截断率15.2→10.2%。含一次预评分，80步49.9GPUh验证60.3高于ReOPD100步60.7GPUh59.8。首turn占池50%却获70%采样，晚token平均权重.12 vs早期.74，实际强偏短轨迹。

定位：§3.2–3.4、表1及成本/权重诊断。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：未运行：同池同总token比较均匀回放、长度匹配采样、仅历史权重、仅token权重和全量；测各turn正确率与长程任务，防止只靠缩短回答降低截断。若长度匹配对照消除收益，则先用简单采样。

代码入口核验：本轮未核验作者公开实现及其可运行性；实验未运行。。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/AdaOPD按来源修正prefix replay-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaOPD按来源修正prefix replay/精读|完整精读与原文]]
