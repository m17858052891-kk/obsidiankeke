---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.00834"
module_id: "module:moira:mechanism"
local_validation: "未运行"
---

# moira：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/moira/精读|Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic]]（v1）。把异质场景建模与价值分层服务一起设计：扩大模型容量不要求所有请求承担相同成本。

## 输入、输出与采用边界

- 输入：用户/广告/序列特征 embedding、独立场景特征 embedding、历史广告位收入与请求量、在线价值档标签。
- 输出：CVR 多任务概率；full/lite 两个服务图与每日广告位路由表。
- 耦合依赖：高吞吐 token-mixing 主干；共享 embedding 双分支训练；按广告位汇总的历史收入；可分池部署
- 接入位置：复杂多场景排序扩容与服务成本分配

## 计算与训练机制

把异质场景建模与价值分层服务一起设计：扩大模型容量不要求所有请求承担相同成本。

## 机制

Moira 的两个改造层次必须分开。MoMixer 以独立场景 embedding 生成 2·sigmoid 门控，对原特征 embedding 逐维调制后切成 T 个 token。每层在初始化时固定无放回随机索引，重新抽取各 token 的内容元素；再给每个 token 拼接独立场景表提供的前缀，且 D_m+D_p=D，保持 PFFN 输入宽度。残差和逐 token FFN 延续 RankMixer 的高并行结构。稀疏混合旨在降低高频特征对低覆盖场景特征的梯度主导，不是学习型稀疏专家路由。

服务层按过去 30 天广告位收入/请求量排序，每日更新标签，使高价值位覆盖 20% 请求。full 100M 与 lite 35M 分支共享 embedding，但都用全量样本训练并回传梯度，避免广告位换档后样本选择偏差；导出为两个推理图、独立服务集群，共用 embedding 服务。这里的价值是历史收入率，不是大模型相对小模型的因果增量收益。

资源比估算：$N_{new}/N_{base}=\rho_H/(1+\Delta QPS_H)+\rho_L/(1+\Delta QPS_L)$；需同硬件、相当容量余量、候选数和 SLA。

## 接口

输入：用户/广告/序列特征 embedding、独立场景特征 embedding、历史广告位收入与请求量、在线价值档标签

输出：CVR 多任务概率；full/lite 两个服务图与每日广告位路由表

依赖：高吞吐 token-mixing 主干；共享 embedding 双分支训练；按广告位汇总的历史收入；可分池部署

## 证据与边界

Table I 在同训练样本、输入和两层网络下，MoMixer-58M / RankUp-58M 都为 137M FLOPs；前者相对生产基线的 Activation/Booking/Order AUC 增量为 0.39%/0.62%/0.21%，后者 0.36%/0.58%/0.17%。Table II 去掉稀疏混合损失 0.025%–0.028% AUC；去场景 tokenization 在 Activation 仅损失 0.002%，不是三模块均有同量贡献。lite 不更新共享 embedding 时 AUC 降 0.10%；独立两表预测近似但存储增 89%。

Table III full/lite QPS 相对基线分别 -54.18%/+17.50%，以 20%/80% 流量混合估得资源比 1.117；若全用 full 则 2.182。这里还包含 FP32→FP16、架构高 MFU 的共同变化，不能把成本收益都归因路由。12 天线上 A/B 的 Table IV：总体 GMV +1.96%，高价值 +2.64%，低价值 +0.64%；总体含未分层 GD 广告。作者报告 P99 满足 SLA，但未给绝对 P99 或显著性区间。

私有腾讯 PCAD 数据、工业部署报告具有真实系统价值，但未公开实验样本/显著性、每档参数搜索及绝对延迟。历史价值不保证增量收益，收入低的新广告位可能有探索需求。高 effective rank 是描述性关联，不证明其导致收益。迁移时应分别验证结构和路由，且不能将整体 GMV 改善解释为单个场景门控收益。

[[研究前沿/Scaling up 与效率/01-论文原文与精读/moira/精读|全文精读]]

## 效果证据和最小采用

Table I 在同训练样本、输入和两层网络下，MoMixer-58M / RankUp-58M 都为 137M FLOPs；前者相对生产基线的 Activation/Booking/Order AUC 增量为 0.39%/0.62%/0.21%，后者 0.36%/0.58%/0.17%。Table II 去掉稀疏混合损失 0.025%–0.028% AUC；去场景 tokenization 在 Activation 仅损失 0.002%，不是三模块均有同量贡献。lite 不更新共享 embedding 时 AUC 降 0.10%；独立两表预测近似但存储增 89%。 Table III full/lite QPS 相对基线分别 -54.18%/+17.50%，以 20%/80% 流量混合估得资源比 1.117；若全用 full 则 2.182。这里还包含 FP32→FP16、架构高 MFU 的共同变化，不能把成本收益都归因路由。12 天线上 A/B 的 Table IV：总体 GMV +1.96%，高价值 +2.64%，低价值 +0.64%；总体含未分层 GD 广告。作者报告 P99 满足 SLA，但未给绝对 P99 或显著性区间。

定位：§IV–V；Tables I–IV；Eq.(2)–(8)。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定时间切分、训练样本和总服务预算，先对比等参数 RankMixer、只加场景门控、只加前缀、只改稀疏混合及完整 MoMixer；再在固定 full/lite 模型上比较随机 20% 路由、历史价值路由和全 lite。记录分场景 AUC/GAUC/校准、各档流量、总 GPU 时间与 P99；FP16 必须给基线同样开启。若结构收益仅来自参数/精度差异，或价值路由在同预算下不优于随机路由、伤害新场景，则否决对应组件。线上 GMV 归因须独立随机 A/B，本地未运行。

代码入口核验：本轮未核验作者公开实现及其可运行性；实验未运行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/moira-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/moira/精读|完整精读与原文]]
