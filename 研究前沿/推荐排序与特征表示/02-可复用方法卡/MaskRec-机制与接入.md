---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2608.27005"
local_validation: "未运行"
---

# MaskRec：机制与接入

来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/MaskRec/精读|Topology-Masked Unified Backbone for Joint Feature Interaction and Multi-Domain Sequence Modeling]]（v1）。用有向attention连接规则统一异构字段与多域历史；DualQ先做候选条件交互，再用全局/域memory汇聚。公开代码可核，主读聚焦拓扑与分组消融。

## 输入、输出与采用边界

- 输入：已知时点的用户/候选/上下文字段、带域标记和时间的多行为序列、可配置有向attention拓扑。。
- 输出：点击条件下的CVR分数和域级汇聚表示；memory为模型内部可学习token，不是持久化用户KV缓存。。
- 耦合依赖：明确域与字段分组语义；同容量/训练量完整attention对照；标签/OOF统计严格时间切分；测量实际SDPA成本而非由mask密度推断速度
- 接入位置：潜在迁移：多入口行为历史与用户/候选字段的受控融合；先作为模型级模块研究，不声称当前业务已接入。

## 计算与训练机制

先为用户U、候选I和上下文C做双向cross-attention：用户查询[I;C]，候选查询[U;C]。两个方向分别pool成交互query，再按行为域用缩放/偏移调制。这里的query是进入主干前的辅助token，不是普通attention运算中临时的Q矩阵。

主干拼接字段、增强query、多域行为、全局memory与各域memory。结构矩阵A定义允许的有向query-key边：

$$\mathrm{TopoAttn}(T)=\mathrm{softmax}(QK^T/\sqrt d+M)V,\quad M_{ij}=0\ (A_{ij}=1),\ -\infty\ (A_{ij}=0).$$

论文原则是保留源内关系，用域memory汇聚域内信息，用全局memory读取所有源，阻断无关域的直接连接。memory是模型内部可学习聚合token，**不是在线每用户持久缓存**。读出memory和增强query，再用BCE训练点击后的CVR。

作者发布的`DomainMemorySemiLocalBackbone`给出更具体的可执行变体：序列读同域局部窗口、域query/memory与全局memory；域memory读本域序列/query及全部memory；非序列读其他非序列、全部memory与各域近期事件。因此跨域信息仍能经memory中转，不能把“禁直接边”写成域间完全隔离。

## 效果证据和最小采用

Table1：同feature pipeline的HyFormer式基线test AUC .824902，MaskRec .834640；去DualQ .833665；多项dense结构一起压成一token .825470，不能当单一分组模块净收益。32/8→16/4 memory仅 .834640→.834589。代码DomainMemorySemiLocalBackbone明确dense SDPA mask，未承诺线性执行。

定位：§3.3 Eq.4–8；§3.5 Eq.13–14；Table1；Appendix A.3；model.py L3474–3640；run_domain_mem_semilocal.sh。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同输入、同参数和预算比较分离骨干、全连接统一骨干、结构mask；独立开关DualQ和字段分组。原文没有同容量full-attention消融，先补这一对照，避免把参数增大或稠密SDPA误认为稀疏执行收益。

代码入口核验：作者MIT仓库 https://github.com/zzhlkw-ai/TAAC2026 可读；README、model.py、启动脚本已保存并核关键mask实现，未运行。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/MaskRec-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/MaskRec/精读|完整精读与原文]]
