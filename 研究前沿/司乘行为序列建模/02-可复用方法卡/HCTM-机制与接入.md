---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.03251"
module_id: "module:HCTM:mechanism"
local_validation: "未运行"
---

# HCTM：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/HCTM/精读|Hierarchical Conditional Transition Memory for Generative Recommendation]]（v1）。把物品内的语义ID共现和跨物品的前缀转移压缩为可检索记忆，用门控残差补充生成式序列主干。

## 输入、输出与采用边界

- 输入：历史物品的4级语义ID、训练集内共现与转移计数；固定SID编码器。
- 输出：加入共现与前缀转移残差的下一物品SID分布。
- 耦合依赖：依赖SID编码与前缀稳定性；索引必须仅用训练期事件；额外embedding/解码开销、新物品和新前缀回退
- 接入位置：SID生成式候选或行为序列中的训练期转移记忆；无SID的现有模型需另行设计表示。

## 计算与训练机制

物品内相邻SID二元组hash到4096槽位，学习向量并向encoder首尾层加残差。decoder用最近完整可见物品的前两级SID作key，训练集统计top8后继前缀。每key的槽位logits以log转移概率初始化，softmax混合两个独立code embedding表；隐状态生成sigmoid向量门，在decoder首尾层注入。训练仍为自回归SID交叉熵，历史key不能含未来目标。前缀表embedding不是输出head行的直接拷贝。

采用边界：主结果围绕seed42，不能声称多训练种子稳健；常数1门不是优化过的常数门。公开协议未证明全局时间外/现网收益，小组件差值缺充分方差归因；更快收敛不等于单步更快，未测生产P99。

## 效果证据和最小采用

【离线整体/组件】4层T5、d128、6heads、ff1024、历史上限120，beam50及合法trie。表1 N10：Beauty完整.0406，TIGER.0355/OneRec.0363；Sports.0220，对照.0197/.0201；Toys.0404，TIGER.0327/SASRec.0353。表2 Toys完整.040431、TIGER.032657、item-only.033105、prefix-only.039444、常数1门.038962，收益主要来自prefix，不能全部归于hash或context gate。表7同RTX4090微基准参数13.128M→13.761M；训练吞吐167821→154771，测试744.5→680.7，训练显存5.21→5.56GiB。

定位：§5–7表1/2/7，附录A4/A6。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定tokenizer、主干及预算，全局时间外比较频率先验、学习前缀表、item hash与完整模型；加入随机地址负对照和学得常数门/上下文门对照。看新旧前缀排序、覆盖、延迟与显存。若简单频率表吸收收益或只在可见前缀成立，否定复杂模块额外价值。数据与预算待确认，未运行。

代码入口核验：全文链接基线GRID仓库 https://github.com/snap-research/GRID；未核实作者HCTM实现，不把基线仓库当作者代码。 原文代码线索：https://github.com/snap-research/GRID。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/HCTM-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/HCTM/精读|完整精读与原文]]
