---
type: "方法卡"
status: "来源已撤回"
created: 2026-12-07
paper_id: "arxiv:2612.04447"
module_id: "module:BusinessControllableARRerank:mechanism"
local_validation: "未运行"
---

# BusinessControllableARRerank：机制与接入

<!-- 版本补读 v2 2026-12-09 -->
## 当前版本与证据边界

作者于2026-12-07撤回，官方Comments为“Need further review from the company”。撤回原因未声称实验造假。本轮移出近期主读及后备池，保留v1历史正文和原文；v2仅归档撤回公告，不标成可读新版论文。

[[研究前沿/推荐排序与特征表示/01-论文原文与精读/BusinessControllableARRerank/精读|当前精读与新版原文]]。以下旧版条目保留为历史，本地未运行。


来源：[[研究前沿/推荐排序与特征表示/01-论文原文与精读/BusinessControllableARRerank/精读|Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation]]（v1）。把自回归列表打分、规则和选择放进静态GPU图，缓存轮间不变量，深层移除候选自环而保留pointwise残差。

## 输入、输出与采用边界

- 输入：候选特征、用户/行为序列、已选前缀、轮内业务参数与可行性mask。
- 输出：显式CTR/CVR及融合分数、按规则逐轮选出的列表。
- 耦合依赖：候选内容在请求内不变才可缓存；位置/动态参数放cache后；多轮训练日志与推理动作分布差异；ODT仍有Q/O/FFN成本
- 接入位置：多候选、多轮打分与选项展示的模型/服务；等应答页表单排序、预分单候选逐轮选择潜在可用，前缀与标签定义待确认。

## 计算与训练机制

s_ti=fθ(i,S<t,c_t)，与可配置业务分数b_ti及可行mask融合argmax。训练按日志展示前缀预测CTR/CVR，input位置建上下文，output位置建slot偏置。首层缓存不随轮变化的内容QKV/U，RoPE在缓存后逐轮应用。深层ODT让所有候选Q只看共享已选contextKV，移除未选候选KV和selfloop，选中后才算该item的KV入cache；空context输出0，pointwise残差/FFN仍在。静态图内统一规则更新/选择，mask可见性与可行性分开。

采用边界：工业电商整套上线结果≠本地交易收益。复杂度O(NLD)说的是attention，Q/O/FFN仍随N；相对dense maskedbaseline的移除二次项不意味着所有优化kernel同量收益。文中生产L40S均值6.76ms与L4压测不同；图执行窗口P99不是完整服务P99。业务参数作为输入不保证分布外调参校准。

## 效果证据和最小采用

【组件】表2 3层+双位置到ODT额外CTR/CVR GAUC +.06/.35百分点；表6只看自身较causal−.21/−.37百分点。公共3集同mask控制均值改善，未据此承诺通用显著性。【系统AB】6地区一周3%流量vs两组汇总基线，订单+2.58%–4.66%，作者报告用户聚类CI>0；不能全归给ODT。PH独立ODT切模表5 order/UU +.87%，GMV+2.98%，该表未给CI。【服务】L4图执行300/1、同首层cache：causal8.937ms→ODT8.185ms；ODT关cache8.931ms。

定位：§3式2–12、图1–7；§4表2–9；附录A训练标签/score。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：同一候选、主干、日志和时间窗，仅换causal/identity/ODT mask，保留残差；再单独开关首层缓存验证输出一致和延迟。测LogLoss/GAUC/按位置校准、列表相关性、完整服务P95/P99，业务参数扫描检验外推。若上下文无增量、弱相关前缀损害预测或服务瓶颈不在该段，否定适配。预算/数据待确认，未运行。

代码入口核验：尚未核实作者公开实现；当前仅论文级机制与测量证据。 原文未列可核验代码入口。。未在本地运行。

[[研究前沿/推荐排序与特征表示/03-实验假设与结果/BusinessControllableARRerank-首个验证|实验假设与失败判据]] · [[研究前沿/推荐排序与特征表示/01-论文原文与精读/BusinessControllableARRerank/精读|完整精读与原文]]
