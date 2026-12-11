---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2607.26500"
module_id: "module:MultiDecoderOneRec:mechanism"
local_validation: "未运行"
---

# MultiDecoderOneRec：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/MultiDecoderOneRec/精读|Multi-Decoder OneRec: Controllable Generative Retrieval for Multi-Objective Industrial Recommendation]]（v2）。共享骨干上的事件专家与去重配额解码，分离不同召回目标。

## 输入、输出与采用边界

- 输入：共享上下文、各事件反馈、SID与固定beam预算。
- 输出：分目标、去重的候选集。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：预分单多目标候选召回；排序的多任务解耦和预算分配。

## 计算与训练机制

General Decoder用曝光NTP更新骨干；事件LoRA用各自正反馈训练并截断对骨干梯度。观看时长L-GBPO对用户近期标准化回报，以正负不同的max分母限制观测token概率更新。按顺序为各专家分配beam配额，拒绝已被前路占用的SID并合并去重。

采用边界：骨干仍被General任务更新，不能称所有专家基座长期冻结；观测token KL代理不等于真实全分布KL；路由次序/配额可能偏向早路，beam耗尽时不保证512。整体增益不能全归于梯度隔离；未核读完整线上协议，不引用线上lift。

## 效果证据和最小采用

【离线对照】Recall512曝光/长看/点赞/观看时长：general .1539/.1833/.1318/.1923；单WT .1219/.1724/.1137/.2041；完整 .1565/.1907/.1391/.2031。无CBS只有207.67独立候选；L2/L3均512而L3更优，说明不只是数量。

定位：§4.3–4.4、§5.3、附录A4、表2–3。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同一候选空间与总beam预算，对比单头、多BOS、专家无去重、专家去重，固定独立候选数复核Recall、覆盖、目标间冲突、P99；若收益消失于等候选数或配额挤占则不接入。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/liuzhao09/Kwai26-Data-Pipeline。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/MultiDecoderOneRec-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/MultiDecoderOneRec/精读|完整精读与原文]]
