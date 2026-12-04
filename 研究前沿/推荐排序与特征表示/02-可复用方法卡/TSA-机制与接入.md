---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.02222"
module_id: "tsa-method"
local_validation: "未运行"
---

# TSA：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/TSA/精读|Tabular Selective Attention]]（v1）。在每个注意力头中用查询—键双线性非负惩罚减去部分 logits；与统一调温不同，它能区分尾部样本与信息集合。

## 输入、输出与采用边界

- 输入：带标签训练行组成的 context、待预测测试行；经各基础模型编码后的 test queries、train keys/values。。
- 输出：各测试行的分类预测，以及按头/层产生的非负行抑制分数；可选输出裁剪后的context。。
- 耦合依赖：要改 ICL 注意力并重新预训练；每头新增 d_k×d_k 矩阵。保留训练行及标签作为推断context；裁剪分数跨head/test-row聚合，依赖层级schedule，不能直接等价为字段Attention或无context的MLP替换。
- 接入位置：表格上下文检索头与Attention稀疏化

## 计算与训练机制

普通调温将同一查询的全部logit差一起放大，尾部质量降低时，较弱但有用的行也会失去权重。TSA 增加 F=ReLU(Q_test W_h K_train^T/sqrt(d_k))，实际权重为 softmax(QK^T/sqrt(d_k)−F)。非负约束使该支路只能压低logit，再由softmax重分配质量；训练行之间通常保持普通注意力，主要改测试行到训练行的交互。每头 W_h 独立，基础预测loss照常训练。

理论先设每头有信息集R与等深尾集T。温度不改变R内部跨度与尾部落差之比；TSA在R完全不受罚、T至少受罚σ的假设下，可以降低尾部质量而不改变R内最弱/最强权重比。这个结论依赖学习到正确掩码，不能保证真实数据中不会误伤R。裁剪则跨头和测试行平均F、从高分开始删行，并设置前几层不剪、置信门与总比例schedule；单独F不决定最终attention，因为原logit同样重要。

## 效果证据和最小采用

§§3–5、表1–2：38个TabArena分类任务，同prior从头预训练。TSA相对vanilla的improvability为14.6%对15.3%，胜率66.1%，Elo1540对1505且区间重叠；预测0.49对0.36秒/千样本，未剪枝时更慢。TabDPT的10个>10K行任务，full-context TSA为3.55%，vanilla4.40%，同full-context胜率80%。

定位：§§3–5；表1–2、5–6；图4–6；附录A/C/D/E。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：值得储备的是“尾部抑制与信息集合覆盖分开控制”的可证伪算子。首验固定同一基础模型、预训练prior、context与总训练预算，在ICL层比较vanilla/温度/等参数TSA；同时统计LogLoss/AUC、有效证据覆盖和含打分裁剪的端到端延迟。若仅靠改变column embedder、增加训练预算或删掉长尾正例才获益，就不归因于TSA。

代码入口核验：论文给作者GitHub https://github.com/daniallegue/TSA；本轮仅核正文所列入口，未执行代码。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/TSA-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/TSA/精读|完整精读与原文]]
