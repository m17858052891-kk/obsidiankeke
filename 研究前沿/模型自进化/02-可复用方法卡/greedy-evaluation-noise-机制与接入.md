---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.01085"
module_id: "module:greedy-evaluation-noise:mechanism"
local_validation: "未运行"
---

# greedy-evaluation-noise：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/greedy-evaluation-noise/精读|Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs]]（v1）。自动迭代必须先测运行配置自己的判分噪声；固定温度和随机种子不足以冻结模型比较。

## 输入、输出与采用边界

- 输入：冻结模型/提示/样本ID；逐条生成与判分；服务image/缓存/调度/硬件/到达顺序元数据。
- 输出：逐条件配对flip率、修复/退化清单、噪声区间与可复核运行配置。
- 耦合依赖：至少重复服务器/顺序；冻结评分器随机源；记录finish_reason；设备和compile缓存可追踪
- 接入位置：自动模型研究的收益验收与回归去噪

## 计算与训练机制

自动迭代必须先测运行配置自己的判分噪声；固定温度和随机种子不足以冻结模型比较。

## 机制

研究把生成文本一致性和正确/错误判决一致性拆开，逐条配对记录lost/gained，不以总体准确率相近宣称行为稳定。Study A 是1.7B HTTP探索；Study B 预注册4B固定离线scheduler，把同进程、warm restart、cold compile、request order、device、batch-invariant模式分别改变。之后又在HTTP高并发条件做服务路径筛查，区分生产到达时序与离线固定队列。

评分器也必须重复：IFEval某些falsy参数被丢弃后由全局random填补，导致相同文本重新评分不同；逐item固定评分seed是文中处理。batch-invariant是否生效依赖模型shape与GPU kernel表覆盖，并不由一个flag无条件保证。



## 接口

输入：冻结模型/提示/样本ID；逐条生成与判分；服务image/缓存/调度/硬件/到达顺序元数据

输出：逐条件配对flip率、修复/退化清单、噪声区间与可复核运行配置

依赖：至少重复服务器/顺序；冻结评分器随机源；记录finish_reason；设备和compile缓存可追踪

## 证据与边界

Study B 2244item，GB300/RTX PRO warm同序重启判分flip约0，换请求顺序3.66%/3.92%，跨设备3.89%，超本机floor3.89pp[2.90,4.97]；但总体准确率只71.0 vs71.3。RTX5080受负载条件影响warm重启2.73%，不应外推所有设备。batch-invariant在sm12x三设备2244文本一致，但GB300冷暖仍3.46%判分flip，预注册跨所有设备一致假设失败。

Study A相同服务进程MMLU文本仅32%一致、判分91.7%一致，夹有另一轮流量，不能当纯进程噪声。后续HTTP并发96、prefix cache关闭仍4.7%–6.1%重启flip；并发1为0。输出预算也会截断：MMLU512token25.2%截断、4K仍2.5%。作者区分探索与确认，以及区间仅条件于已运行样本而非完整run-to-run方差。

仅两个Qwen模型、特定vLLM构建和Blackwell设备；没有证明一般模型迭代收益常被推翻。单对冷启动证据有限，编译核选择解释未逐kernel定位。判分flip率不是准确率降低百分比，也不能把不同改变的flip率相加。更严确定性模式还可能改变基准分数本身。

[[研究前沿/模型自进化/01-论文原文与精读/greedy-evaluation-noise/精读|全文精读]]

## 效果证据和最小采用

Study B 2244item，GB300/RTX PRO warm同序重启判分flip约0，换请求顺序3.66%/3.92%，跨设备3.89%，超本机floor3.89pp[2.90,4.97]；但总体准确率只71.0 vs71.3。RTX5080受负载条件影响warm重启2.73%，不应外推所有设备。batch-invariant在sm12x三设备2244文本一致，但GB300冷暖仍3.46%判分flip，预注册跨所有设备一致假设失败。 Study A相同服务进程MMLU文本仅32%一致、判分91.7%一致，夹有另一轮流量，不能当纯进程噪声。后续HTTP并发96、prefix cache关闭仍4.7%–6.1%重启flip；并发1为0。输出预算也会截断：MMLU512token25.2%截断、4K仍2.5%。作者区分探索与确认，以及区间仅条件于已运行样本而非完整run-to-run方差。

定位：§3–5；Tables1–5；预注册H1a/H1b。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：在任何候选变更前，冻结模型做至少3次fresh server、2种请求顺序，并分别复算同一输出的评分。记录文本字节一致率、判分lost/gained、截断率及paired区间；新旧版本使用相同服务条件和独立复测，不能只重跑获胜候选。若新收益落在无变更floor内，或只由输出预算/评分器随机数解释，则不接受更新；先修验收配置。未运行。

代码入口核验：作者提供 mom-lab 与 preregistrations 仓库及上游issue；原文称Study B outcome将补充、Study A完整generation需向作者索取。本轮未核实际仓库工件，未运行。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/greedy-evaluation-noise-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/greedy-evaluation-noise/精读|完整精读与原文]]
