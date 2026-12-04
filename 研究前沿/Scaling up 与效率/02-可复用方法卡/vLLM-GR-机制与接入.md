---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "web:vllm-gr-20261123"
local_validation: "未运行"
---

# vLLM-GR：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/vLLM-GR/精读|Announcing vLLM-GR: Efficient Inference for Generative Recommendation]]（official-release-2026-11-23+docs-2026-11-30）。官方工程发布：在单次引擎请求内完成宽beam SID生成，共享prompt KV并在设备侧完成受目录约束的候选选择；实测口径与支持范围均有限。

## 输入、输出与采用边界

- 输入：OneRec等已实现模型的历史prompt、SID词表/目录约束、beam各步宽度、返回候选数、匹配的模型/目录版本。。
- 输出：合法候选SID及累计log-prob分数；这些序列似然不是校准点击/完单概率。。
- 耦合依赖：已有支持的生成式模型和SID目录；固定精度/候选池宽度/约束/图捕获配置；CUDA或Ascend运行环境；模型更新排空、目录版本一致；同计时边界端到端压测
- 接入位置：潜在迁移：若未来采用SID生成式召回，可研究历史KV共享与宽beam服务；现有排序/履约模型不因此具备即插即用接入条件。

## 计算与训练机制

普通逐步调用容易反复把beam选择结果搬回主机。vLLM-GR用一次请求创建贯穿prefill和全部decode的beam session，由EngineCore调度各阶段，设备侧记录存活分支的token、score和parent；下一步按parent读取对应suffix KV。

不同beam共享历史prompt KV；只有分叉后的suffix状态随parent变动。主机准备下一阶段与设备计算重叠，设备内做目录约束、TopK和beam后处理，减少每步同步。跨请求还能利用vLLM prefix cache，但只有匹配prompt blocks可复用，不能等同所有用户历史永久命中。

输入是已支持模型的历史prompt、SID目录和每步搜索宽度；输出为SID及累计log-prob，不是校准CTR或完单率。动态目录是防止生成不存在物品的约束，不是排序效果保证。

**实际支持范围。** 当前README仅列OneRec-1.7B生成候选；对给定候选集合打分仍为planned。CUDA/Ascend的ModelRunner和图捕获边界不同。模型权重更新要求实例排空；在线目录替换只在CUDA异步beam路径，Ascend需启动时加载。gRPC仍experimental，CPU包只用于打包/host检查，不宣称CPU推理支持。

## 效果证据和最小采用

官方2026-11-23博客：H20/B8/W256 P99 369.4ms，SGLang1280.1、SID-GR428.1；但RTX PRO6000/B1/W256 SID-GR28.25优于GR29.21。RTX数据仅48 timed batches且SGLang候选池2W、其余W；不同硬件计时/目录约束不一致。README称 supplied-candidate ranking planned，目前支持OneRec生成。

定位：官方博客Inside Architecture/Performance Evaluation；README About/fast/support；docs/user_guide/feature_compatibility.md；quickstart.py。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：作为生成式候选服务工程储备；同模型、精度、目录约束、beam/返回数、硬件与计时边界对照，先验证正确性再测P99。已有候选精排尚在计划中，不能当当前CTR模型替代品。

代码入口核验：官方Apache-2.0仓库可读；README 4381字符、兼容矩阵4293字符、quickstart说明2007字符及301字符示例入口已保存。入口委托offline_beam_search，未核该实现和kernel，未执行。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/vLLM-GR-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/vLLM-GR/精读|完整精读与原文]]
