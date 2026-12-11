---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.02892"
module_id: "module:AdaOPD:mechanism"
local_validation: "未运行"
---

# AdaOPD：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaOPD/精读|AdaOPD: Mitigating Language-Style Gap in On-Policy Distillation for Medical VLM Post-Training]]（v1）。用可测的师生残余差异调整SFT与在线蒸馏权重，缓解学生采样不到专门词汇并陷入重复的问题。

## 输入、输出与采用边界

- 输入：固定多模态教师、学生rollout、教师预生成目标、带图像和去图像的教师token概率。
- 输出：SFT与OPD的动态混合损失及学生模型。
- 耦合依赖：每个rollout多一次去图像教师前向；要求可获得教师概率；fresh-token过滤、τ阈值依验证选择而非定理推导
- 接入位置：多教师蒸馏与模型自进化训练目标；潜在迁移至推荐序列教师/学生，业务落点待确认。

## 计算与训练机制

固定上下文下 log(p_student/p_teacher_with_image)=g−e，其中g=log(p_student/p_teacher_no_image)、e为图像带来的教师概率差。OPD对低学生概率token的梯度权重趋零，SFT提供教师目标覆盖。对不重复4-gram的fresh tokens均值g做0.9EMA，μ=clip((gbar−τ)/max(gbar0−τ,1),0,1)，L=(1−μ)LOPD+μLSFT。默认τ=1nat但每场景验证选择；过滤后gbar仅是原gap的代理。

采用边界：医疗报告/VQA、少量师生组合；g不是纯语言风格量，还混有内容与学生图像依赖。局部梯度分析不证明全训练稳定，经验阈值不能照搬推荐。自适应优势须与充分调优且算力匹配的固定调度比较。

## 效果证据和最小采用

【三seed离线】单教师2B的1/RadCliQ：AdaOPD .931±.005、OPD .726±.074；IU外部集1.950±.030 vs1.749±.094。OPD多轮重复，AdaOPD稳定。附录S12显示调好的100步cosine在单教师与AdaOPD持平；迁至双教师时AdaOPD在MIMIC高.022，但IU差−.003，并非所有场景优胜。S14的重复惩罚、低LR、初始KL多为单seed，均没消除该设置崩溃。完整训练4×A40耗时2.1h，OPD1.8h、GKD2.6h。

定位：§3.2–3.4式3–11；§5表1/2；附录S12固定调度、S14简单OPD修复。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定教师数据、学生初始化和训练算力，比较纯SFT、纯OPD、充分调优固定混合、两阶段、自适应混合；报告目标任务质量、重复/塌缩率、教师调用成本与跨分布迁移。若同预算固定调度已吸收收益则不引入在线gap测量。概率接口、数据和预算待确认，未运行。

代码入口核验：作者完整实现尚未核实。 原文代码线索：https://github.com/JornyWan/AdaOPD。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/AdaOPD-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaOPD/精读|完整精读与原文]]
