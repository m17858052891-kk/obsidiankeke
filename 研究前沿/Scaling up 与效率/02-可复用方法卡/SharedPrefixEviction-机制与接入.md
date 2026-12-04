---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2612.00909"
module_id: "sharedprefixeviction-method"
local_validation: "未运行"
---

# SharedPrefixEviction：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/SharedPrefixEviction/精读|Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt]]（v1）。将共享前缀从每会话驱逐预算豁免；收益主要是工具文档保留和合法调用恢复，前提是缓存确实跨请求共享。

## 输入、输出与采用边界

- 输入：相同系统前缀、录制的SWE-agent会话窗口、KV驱逐策略与每会话私有预算。。
- 输出：保留完整共享前缀与选定私有历史的KV视图；论文评测事实回忆、下一条合法命令及与全缓存命令的一致性。。
- 耦合依赖：块级前缀共享及引用计数、1,136-token共享区；kvpress0.5.5的拷贝式稀疏cache；调用格式解析器和只计全缓存能答且无上下文不能猜的测试题。
- 接入位置：共享前缀的多实例推理 KV 预算与隔离边界

## 计算与训练机制

比较published(b)、exempt(b)和无共享下等条目published(b+P)。共享时前缀驻留一次，exempt给私有历史完整b；原kvpress若选择少量前缀条目会复制进私有预算，挤占历史。因而共享前缀不应与会话私有KV按同一个释放收益打分。

保留共享区不需要重训驱逐算法，但不是无条件‘免费’：每decode仍多读P个条目，且只有真实共享驻留时才无额外每请求存储。若引擎支持在共享副本上mask而不复制已选前缀，published也可把b全给私有历史，论文优势中的私有历史份额收益会缩小。

## 效果证据和最小采用

§III–V、表II–III：215个固定约8K窗口，1/8预算下attention/position策略留前缀≤14%；豁免后签名回忆通常98–100%，合法调用增加10–22pp，但同命令只增2–7pp。Qwen7B容量估算139全缓存会话对734压缩共享会话，属于内存上限而非实测吞吐。

定位：§III.A–G、IV.A–D、V；表II、III；附录D/E。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：优先核对现有研究agent/服务缓存的物理共享是否让前缀驱逐失去释放收益。首验同实际GPU总字节、同解码预算比前缀豁免、原策略和共享mask策略，报告合法工具调用、任务成功、私有事实召回、P99和吞吐；若没有真实共享或只改语法不改任务成功，缩小适用结论。

代码入口核验：正文有作者 agent-kv-eviction 与kvpress入口；只核论文配置，未运行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/SharedPrefixEviction-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/SharedPrefixEviction/精读|完整精读与原文]]
