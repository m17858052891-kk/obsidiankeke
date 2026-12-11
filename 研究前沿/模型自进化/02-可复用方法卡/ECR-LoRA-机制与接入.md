---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.02986"
module_id: "module:ECR-LoRA:mechanism"
local_validation: "未运行"
---

# ECR-LoRA：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/ECR-LoRA/精读|ECR-LoRA: Evolving Core LoRA and Complementary Residual LoRAs for Class-Incremental Learning]]（v1）。把持续更新的共享Core与冻结的历史Residual分开组织；收益主要来自共享更新和推理先验，专门重权与扰动的优势有限。

## 输入、输出与采用边界

- 输入：预训练ViT、带任务边界的连续分类数据、Core和逐任务LoRA bank。
- 输出：更新后的共享Core、冻结Residual bank和全部已见类别预测。
- 耦合依赖：任务边界已知、分类协议、每任务新增adapter；全扫描推理随任务数增长。
- 接入位置：持续更新的共享排序/履约表征加场景适配模块；视觉分类证据尚未迁移到表单或司乘模型。

## 计算与训练机制

前6层Core、后6层Residual。Core固定旧A、训练零初始化B增量，用输出子空间投影惩罚抑制漂移；四个minibatch平方梯度估计支持度，eta=Fnew/(Fmem+Fnew+eps)后合并并SVD重参数化。Residual对Core错例加权，但损失梯度仍经过完整路径；RMC加入冻结历史Residual产生的特征扰动。推理扫描全部专家，以共享Core的分任务熵给专家分数减罚。最小采用单元是共享/专属分工及其严格对照，不把所有辅助损失绑成必选。

采用边界：不能把Core整体收益归给CER/RMC；两辅助项不具有已证实的独立普适增益。旧adapter冻结仍不能保证共享Core变化和路由下的旧任务预测不变。存储和推理随任务数增加；预训练覆盖和不同分类器协议影响横向比较。

## 效果证据和最小采用

【离线系统/三种子】独立bank→共享Core在ImageNet-A为55.02→60.22，CIFAR100却86.89→86.71；完整all-scan为62.29/87.35，再加Core-prior64.18/89.22。表A6同预算对照显示CER与完整路径错例重权相当，RMC与等范数随机扰动差距小于种子波动；ImageNet-R多数变化在0.2pp以内。任务数5→20时Core-prior batch1延迟72.41→254.34ms。

定位：§3、§4.1–4.4、表1–2、附录D表A6与成本表、附录E。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定数据时间段、参数量、步数和旧任务回测集，对比全量微调、独立adapter、共享+专属、再单独加入Core-prior；只有看到基础分工增益后再检验错例重权和等范数随机扰动。记录旧域/新域校准、收益代理、任务数增长下P99；若强基线同预算胜出或P99不可接受则不采用。数据与预算待确认，未运行。

代码入口核验：原文指向 https://github.com/ClementFYJ/ECR-LoRA；未静态核验仓库内容，未执行。 原文代码线索：https://github.com/ClementFYJ/ECR-LoRA；https://github.com/ClementFYJ/ECR-LoRA。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/ECR-LoRA-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/ECR-LoRA/精读|完整精读与原文]]
