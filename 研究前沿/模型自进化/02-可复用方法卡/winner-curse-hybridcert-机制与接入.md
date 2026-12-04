---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.41071"
local_validation: "未运行"
---

# winner-curse-hybridcert：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/winner-curse-hybridcert/精读|When the Winner's Curse Protects: Exact Update Audits After LLM Model Selection]]（v1）。在预先固定更新方案的条件下，复用选模父模型得分做精确升级审核。

## 输入、输出与采用边界

- 输入：选模父分数、预定 child、成对二元评分、评分预算。
- 输出：通过/不通过及虚拟新增端点评分节约。
- 耦合依赖：更新 recipe 预先固定；条件 iid；同来源分布和二元评分规则；新鲜对照；预定 horizon
- 接入位置：固定更新方案的模型升级审核

## 计算与训练机制

**最小采用：**只对更新方案预登记、数据隔离明确的批次，用缓存父分数和新 child 分数做离线回放；先实现 endpoint 精确检验，再加 deterministic completion certificate。输入二元成对结果、selection 身份、预定 horizon；输出通过/不通过和省去的评分单元。

**整包采用：**选模、候选更新 recipe、校准与审计统一登记。对通常反复看验证集改模型的自动研究循环，前置条件很可能不满足，此时应采用独立 fresh 审核或其他自适应有效方案。作者仓库可读，`hybridcert.py` 和评估数组/脚本存在，已保存核心文件；未运行。

## 效果证据和最小采用

224 个实际微调 cohort；Banking77 G2b 配方组在 B=256 的完整流回放中，平均省去 71.4% 虚拟新增端点评分；未测实际时间/token/费用。

定位：§2–4，Theorem 3.3，§5 局限，Appendix A.8/C.8。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：先冻结父/子更新配方，在同分布、同二元评分规则下固定新增端点预算，对比 FreshExact、Fresh-U 与 Hybrid；测假升级、真提升接受和虚拟新增端点成本。若 child 看过 selection 后调整、行非 iid 或分布/评分变更，不采用认证结论。

代码入口核验：作者链接实际可访问；已核对根目录、完整文件树和 README，未安装或运行。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/winner-curse-hybridcert-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/winner-curse-hybridcert/精读|完整精读与原文]]
