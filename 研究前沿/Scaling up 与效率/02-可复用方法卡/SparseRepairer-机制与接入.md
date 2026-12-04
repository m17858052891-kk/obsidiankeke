---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2611.38285"
module_id: "sparserepairer-method"
local_validation: "未运行"
---

# SparseRepairer：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/SparseRepairer/精读|Sparse Attention with Entropy-Triggered KV Refresh]]（v2）。稀疏entropy触发对上次修复以来的生成suffix重新dense编码，修复历史KV后再采样；区分本步误差与继承误差。

## 输入、输出与采用边界

- 输入：原始prompt、稀疏decode缓存、保留的生成token及自上次refresh以来的suffix、当前预测entropy。。
- 输出：修复的KV历史及dense下一token分布，随后恢复稀疏decode。。
- 耦合依赖：先denseprefill；Quest/TidalDecode backend、minimum8token间隔；原token须保留以便回放，完整KV仍存在，主要减少访问而非容量。阈值按基线entropy近似匹配refresh率。
- 接入位置：稀疏解码中累计 KV 偏差的选择性重算

## 计算与训练机制

固定dense轨迹同prefix分支，将历史KV dense/sparse与当前attention dense/sparse做2×2干预，发现当前步恢复dense不足以清除先前生成状态污染。部署先算sparse entropy，超过h且距上次≥8则重放未修复suffix，读前面已dense缓存并替换suffixKV。

refresh只能改变当前及未来分布，不会改已生成的错误token。entropy是敏感性代理，非语义错误概率；高entropy与随机同率对照帮助区分‘何时多算’与单纯多算。

## 效果证据和最小采用

§3表1：MATH高entropy干预，dense82.5%，仅局部稀疏81.3%、仅历史污染74.5%、两者71.7%。主表2同Quest448：Qwen8B67.0→83.9且token13274→6932，仍低dense86.3%。表5独立按dense长轨迹选Math87，2048budget修复75.86%、35.07min，对周期74.71%、38.09min、dense75.86%、45.89min。

定位：§§3–5；表1–6；图2–7；附录A.2/4、B。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：优先读其局部/继承误差拆分和同后端触发对照，适合研究agent推理效率的可证伪首验。固定缓存budget和总refresh计算，比周期、随机、entropy与直接加预算，报成功率、截断/循环率及完整wallclock；若只有短输出格式改善或加预算更划算，放弃触发器。

代码入口核验：原文给出pagedKV/continuousbatch/CUDAGraphs原型及匹配后端配置；未运行复现。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/SparseRepairer-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/SparseRepairer/精读|完整精读与原文]]
