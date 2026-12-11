---
type: "方法卡"
status: "待验证"
created: 2026-12-08
paper_id: "arxiv:2602.21677"
module_id: "module:TrieRec:mechanism"
local_validation: "未运行"
---

# TrieRec：机制与接入

来源：[[研究前沿/司乘行为序列建模/01-论文原文与精读/TrieRec/精读|Trie-Aware Transformers for Generative Recommendation]]（v2）。用SID前缀树的路径上下文及两两拓扑关系增强序列注意力。

## 输入、输出与采用边界

- 输入：可用历史SID和当前生成前缀。
- 输出：拓扑增强序列表示。
- 耦合依赖：依赖原文列出的数据、训练与评估条件；迁移未验证。
- 接入位置：司乘历史编码或生成式召回的层次物品/行为表示；原SID推荐器优先。

## 计算与训练机制

TAE拼接一个历史物品完整SID路径，经MLP及按深度投影加入token表示；仅作用于完整已观察的encoder历史。TRE用LCA深度与到LCA的两段距离索引可学习attention bias；decoder只允许BOS和已知前缀，并保留因果mask。

采用边界：额外训练/推理时间存在；未核实端到端生产P99和线上收益。拓扑依赖SID质量，不能给decoder目标偷看完整路径；简单相似度不是无效基线，应保留。

最小采用单元以首验中的必要机制组合为准；未核验独立性的部件不宣称可单独插拔。

## 效果证据和最小采用

【消融】表2 Beauty N@10 .0464，去TAE .0442、去TRE .0444；ML1M .1129，去TAE .0946。【等参数】附录表7对齐拓扑在12项比较胜随机路径/随机LCA；简单prefix cosine可恢复部分但非全部收益。

定位：§3、§4.3/4.5、表2、附录G与表7、实现说明。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定SID字典、样本、Transformer和预算，比较原编码、TAE、TRE、随机拓扑等参数及prefix cosine；对历史与目标做信息可见性检查，测Recall/NDCG、长尾与P99。若随机拓扑同样好或出现未来信息则否决。 数据与预算待确认；本地未运行。

代码入口核验：[原文所列入口](https://github.com/cynthia-shengjia/Generative-Recommendation-Benchmark)：已回读仓库标题与README确认论文对应；未逐文件核验实现，未执行。。未在本地运行。

[[研究前沿/司乘行为序列建模/03-实验假设与结果/TrieRec-首个验证|实验假设与失败判据]] · [[研究前沿/司乘行为序列建模/01-论文原文与精读/TrieRec/精读|完整精读与原文]]
