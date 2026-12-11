---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2603.15553"
module_id: "module:Bootleg:mechanism"
local_validation: "未运行"
---

# Bootleg：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/Bootleg/精读|Self-Distillation of Hidden Layers for Masked Self-Supervised Representation Learning]]（v3）。同时预测教师多深度的独立标准化表示，减少只追逐末层目标的表示坍塌。

## 输入、输出与采用边界

- 输入：masked输入与EMA教师完整输入的多个层输出。
- 输出：多层masked表示预测与表征。
- 耦合依赖：视觉证据，行为mask必须保持在线时间边界；目标拼接扩大预测头。
- 接入位置：行为序列/表征模型的自监督目标与持续训练稳定性。

## 计算与训练机制

教师取第1/4/8/12等均匀层，每位置每层分别zscore后拼接，student只见未mask输入，预测器分别处理四mask区域。保持CLS/register与mask修复条件一致，才能单独测多层目标。

采用边界：整体对IJEPA收益不全归多层目标；吞吐近似相同为作者测量且不含周期监控，跨模态待验证。

## 效果证据和最小采用

【同配方目标对照】IN1k frozenPatch末层56.7、间隔层concat67.8、同层average57.2；ADE20K linear18.8→26.6。三种子整套BootlegPatch67.2±.6对IJEPA51.5±2.9，但整套还改mask bug、register、warmup/EMA。1200epoch末层坍塌而多层保持有效秩。

定位：§4、表2、§6.5、附录H.1/E。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：冻结其余架构mask和EMA，仅对照末层、间隔多层concat、平均多层与随机层；等参数预测头、测未来任务与有效秩/长训练稳定性。预算待确认，未运行。

代码入口核验：官方链接 https://github.com/scottclowe/bootleg；配置内容尚未静态核验。 原文代码线索：https://github.com/scottclowe/bootleg；https://github.com/scottclowe/bootleg；https://github.com/visipedia/inat_comp/tree/master/2021；https://github.com/facebookresearch/ijepa/blob/52c1ae95d05f743e000e8f10a1f3a79b10cff048/src/train.py#L58-L60。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/Bootleg-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/Bootleg/精读|完整精读与原文]]
