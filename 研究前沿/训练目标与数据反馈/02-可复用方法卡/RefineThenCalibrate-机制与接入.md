---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2501.19195"
module_id: "module:RefineThenCalibrate:mechanism"
local_validation: "未运行"
---

# RefineThenCalibrate：机制与接入

来源：[[研究前沿/训练目标与数据反馈/01-论文原文与精读/RefineThenCalibrate/精读|Rethinking Early Stopping: Refine, Then Calibrate]]（v3）。按校准后的验证损失选checkpoint，再进行最终校准。

## 输入、输出与采用边界

- 输入：见机制和适用条件。
- 输出：见机制。
- 耦合依赖：与原论文训练和评估条件一起使用，迁移未验证。
- 接入位置：接受率/履约概率模型的checkpoint选择与校准。

## 计算与训练机制

每epoch拟合单参数温度映射，最小化校准后验证proper loss作为refinement代理；正逆温度beta上logloss凸，用导数二分求解；Laplace平滑避免验证全对时无限置信。

采用边界：有限温度族只是refinement有偏代理；同验证集多次选epoch/超参/温度有选择偏差，最小验证风险不是保证测试收益；未读取图中逐点数值，不报统一百分比。

## 效果证据和最小采用

【多数据实证】196表格任务、5切分、30配置，并有视觉10次重复；10K以上65任务总体改善，较小/容易数据更不明确；TS本身不改argmax，但选择不同checkpoint可能改变AUC/准确率。

定位：§4.2、§5、附录D/F3、图5–6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：复用已存checkpoint和logits，按时间分选模/校准/封存测试，对比原始logloss、Brier、TS后logloss选模；评时外logloss、校准、分组/预算决策，若只验证集变好则否决。 预算待确认；本地未运行。

代码入口核验：论文列出的代码入口见原文元数据；除特别注明外，仓库内容未静态核验，未执行。 原文代码线索：https://github.com/probkit/probmetrics；https://github.com/eugeneberta/RefineThenCalibrate-Vision；https://github.com/eugeneberta/RefineThenCalibrate-Theory；https://github.com/rishabh-ranjan/torchcal。未在本地运行。

[[研究前沿/训练目标与数据反馈/03-实验假设与结果/RefineThenCalibrate-首个验证|实验假设与失败判据]] · [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RefineThenCalibrate/精读|完整精读与原文]]
