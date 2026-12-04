# 模型自进化 · 论文原文与精读

[[研究前沿/模型自进化/README|方向入口]]

<!-- 自动索引开始 -->
### 方法、对照与适用边界

- [[研究前沿/模型自进化/01-论文原文与精读/TemperatureNotKnowledge/精读|TemperatureNotKnowledge｜自训练后更自信，是真的更会预测了吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/STABLE/精读|STABLE｜增量更新时，固定正则系数是否足以控制遗忘？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SciSelect-Gym/精读|SciSelect-Gym｜自动实验推荐了五个方案，排第一的真的最好吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/MoTE/精读|MoTE｜新增任务时怎样保住已有路由？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SPARC/精读|SPARC｜自动实验怎样按独立预测证据组合多个模型？]]
- [[研究前沿/模型自进化/01-论文原文与精读/C3L/精读|C3L｜持续学习准确率没掉，解释是否已转向捷径？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CLEAN/精读|CLEAN｜冻结旧表示就能保证旧预测不变吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/DriftMemoryLoRA/精读|DriftMemoryLoRA｜更新记忆表与LoRA，分别损伤哪类旧能力？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ActiveSchedule/精读|ActiveSchedule｜主动选样本的准则应该随训练阶段变化吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/LaAgenteOptima/精读|LaAgenteOptima｜自动实验必须怎样留存失败和资源消耗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/TabDAG/精读|TabDAG｜怎样约束自动造特征，减少无效试验和时点泄漏？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SIM/精读|SIM｜自动实验跨轮记住失败，能提高下一轮选题质量吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/OnlineAdaptation/精读|OnlineAdaptation｜增量更新怎样避免用未来标签，且不输冻结基线？]]
- [[研究前沿/模型自进化/01-论文原文与精读/HeldOutActionPlans/精读|HeldOutActionPlans｜预测变准了，没见过的策略动作也能排对吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AnytimeSurvival/精读|AnytimeSurvival｜持续盯指标时，怎么控制错误晋级？]]
- [[研究前沿/模型自进化/01-论文原文与精读/BetweenRoundController/精读|BetweenRoundController｜历史该给提议器，还是也给定下一轮方向的控制器？]]
- [[研究前沿/模型自进化/01-论文原文与精读/MLE-Agents/精读|MLE-Agents｜离线选模指标怎样先验证能否解释线上结果？]]
- [[研究前沿/模型自进化/01-论文原文与精读/HydroMind/精读|HydroMind｜有哪些最小记录能减少自动实验结论不能复核？]]
- [[研究前沿/模型自进化/01-论文原文与精读/GeoReplay/精读|GeoReplay｜给新城市适配时，能否不忘旧城市？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CostAwareFeatureOptimization/精读|CostAwareFeatureOptimization｜自动特征迭代怎样把单模型损失和全链路成本一起管？]]
- [[研究前沿/模型自进化/01-论文原文与精读/Pro2Agent/精读|Pro2Agent｜自动研究怎样避免沿着同一模型思路不停碰运气？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CoLiR/精读|CoLiR｜增量训练时，历史样本要均匀复习还是挑更可能纠正旧错误的？]]
- [[研究前沿/模型自进化/01-论文原文与精读/BOASS/精读|BOASS｜仿真选出的搜索范围要当硬约束还是软先验？]]
- [[研究前沿/模型自进化/01-论文原文与精读/GovernedAutoresearch/精读|GovernedAutoresearch｜自动实验怎样保证失败和早停也能复核？]]
- [[研究前沿/模型自进化/01-论文原文与精读/DuoCL/精读|DuoCL｜标签逐步回来时，快头和慢主干能否分预算更新？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SageEvolve/精读|SageEvolve｜自动优化停滞时，怎样查到底哪个切片值得继续？]]
- [[研究前沿/模型自进化/01-论文原文与精读/PADRE/精读|PADRE｜延迟标签下的在线更新，能否靠旧相似时段少走弯路？]]
- [[研究前沿/模型自进化/01-论文原文与精读/BGAA/精读|BGAA｜不用重训时，怎样避免把坏视图混入预测？]]
- [[研究前沿/模型自进化/01-论文原文与精读/NetflixCumulativeHoldback/精读|NetflixCumulativeHoldback｜怎样衡量连续多轮推荐更新的累计收益？]]
- [[研究前沿/模型自进化/01-论文原文与精读/GradSim/精读|GradSim｜新样本只训练一部分时，怎样减少持续更新退化？]]
- [[研究前沿/模型自进化/01-论文原文与精读/PESO/精读|PESO｜增量微调能否用一个轻量适配器保住旧偏好？]]
- [[研究前沿/模型自进化/01-论文原文与精读/RideGym/精读|RideGym｜派单模型排名对探索噪声是否稳定？]]
- [[研究前沿/模型自进化/01-论文原文与精读/UCLIR/精读|UCLIR｜旧训练样本不能回放时，如何保留过去学到的表示？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SALVES/精读|SALVES｜自动特征搜索能否借历史消融记录预测每个特征的边际价值？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SalienceMaskedLoRA/精读|SalienceMaskedLoRA｜增量微调时，按旧任务重要性保护通道能减缓遗忘吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/LieBracketForgetting/精读|LieBracketForgetting｜哪些旧任务遗忘可以用旧模型导数摘要预警？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AlphaWiSE/精读|AlphaWiSE｜增量训练的两份版本能否通过少量校准样本合并？]]
- [[研究前沿/模型自进化/01-论文原文与精读/WeightCoding/精读|WeightCoding｜能否只改已训练排序模型的小部分权重，快速验证并晋级？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AutoresearchFolding/精读|AutoresearchFolding｜自动研究能否保留失败经验而不让上下文变长？]]
- [[研究前沿/模型自进化/01-论文原文与精读/Continual-ThreeInterfaces/精读|Continual-ThreeInterfaces｜连续更新后退化，发生在表示、读出头还是旧任务路由？]]
- [[研究前沿/模型自进化/01-论文原文与精读/WhichFailure/精读|WhichFailure｜自动研究要修的是格式、程序执行，还是模型判断？]]
- [[研究前沿/模型自进化/01-论文原文与精读/DOSE-DomainPreview/精读|DOSE-DomainPreview｜新域已有无标签样本，怎样提前适配且保护旧场景？]]
- [[研究前沿/模型自进化/01-论文原文与精读/DUET-Projection/精读|DUET-Projection｜两个新旧模型端点能否在保留各自行为的前提下靠拢？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ContinualDrive/精读|ContinualDrive｜离线分数越来越好，持续更新是否可以照常晋级？]]
- [[研究前沿/模型自进化/01-论文原文与精读/RecurSciBench/精读|RecurSciBench｜自动研究从旧实验学到的经验，到了全新任务族还有效吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ActivationLoadBalancing/精读|ActivationLoadBalancing｜持续学习表现变差时，是否可以只调整神经元激活频率？]]
- [[研究前沿/模型自进化/01-论文原文与精读/VISE-ToolContracts/精读|VISE-ToolContracts｜自动研究跑错了，应修工具接口说明还是训练策略？]]
- [[研究前沿/模型自进化/01-论文原文与精读/PipelineCostTuning/精读|PipelineCostTuning｜同一个自动化流程配置，是否应该覆盖所有类型的任务？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CALD/精读|CALD｜输入分布变了，怎样尽早区分有害变化和无害变化？]]
- [[研究前沿/模型自进化/01-论文原文与精读/EvoLink-Bench/精读|EvoLink-Bench｜模型自进化的收益来自保留产物，还是来自真正学到新流程？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ContLoRA/精读|ContLoRA｜不留原样本，能否用旧类统计约束增量模型？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CARE-OPD/精读|CARE-OPD｜实验轨迹中应复用哪些能追溯到真实结果的步骤？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SACK/精读|SACK｜学习新分组时，按已知概念优先采样再回归均匀有收益吗？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ParameterIPFP/精读|ParameterIPFP｜多个可观测指标能否一起约束仿真器参数分布？]]
- [[研究前沿/模型自进化/01-论文原文与精读/DriftAlarmProtocol/精读|DriftAlarmProtocol｜检测慢、误报多和对同一变化反复告警，如何单独评价？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CoSE/精读|CoSE｜新向量增量适配时，怎样保留旧分数回退并看覆盖偏差？]]
- [[研究前沿/模型自进化/01-论文原文与精读/WeightRec/精读|WeightRec｜用可撤销的参数补丁迭代序列模型，怎样防止短样本自我匹配？]]
- [[研究前沿/模型自进化/01-论文原文与精读/FINDER/精读|FINDER｜从失败研究轨迹里学到什么，能在下一批任务里复用？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ExperienceRecommender/精读|ExperienceRecommender｜带反馈的推荐对话，验证过的经验能否跨上下文重用？]]
- [[研究前沿/模型自进化/01-论文原文与精读/DriftDetectionVsAction/精读|DriftDetectionVsAction｜更快发现漂移，什么时候反而让重训策略更差？]]
- [[研究前沿/模型自进化/01-论文原文与精读/UnmixDrift/精读|UnmixDrift｜标签晚到时，能否只调影响预测的那部分分布偏移？]]

- [[研究前沿/模型自进化/01-论文原文与精读/MARS/精读|MARS｜复杂推荐链路的模型、候选量和融合参数，能否由近线策略按用户统一配置？]]

- [[研究前沿/模型自进化/01-论文原文与精读/shapevo-fe/精读|能否用模型实际使用的特征反馈，替代只看整套程序总分的盲变异？]]

- [[研究前沿/模型自进化/01-论文原文与精读/lit-continual-learning/精读|同等可训练参数预算下，更新原始权重稀疏坐标能否减少任务干扰？]]

- [[研究前沿/模型自进化/01-论文原文与精读/sampler-replay/精读|量化及陈旧权重造成训练推理失配时，能否更好近似采样器梯度？]]

- [[研究前沿/模型自进化/01-论文原文与精读/winner-curse-hybridcert/精读|选出最优父模型后，已付费的父分数何时能安全复用？]]

- [[研究前沿/模型自进化/01-论文原文与精读/branchcert/精读|同一父模型和任务表上的重复评估，如何减少成本且保留停止有效性？]]

- [[研究前沿/模型自进化/01-论文原文与精读/tame-acceptance/精读|每步总体提高时，怎样避免某个群体在多轮中缓慢退化？]]

- [[研究前沿/模型自进化/01-论文原文与精读/measure-then-revise/精读|自动搜索生成的计算分配器超预算时，修订是否比直接淘汰更省搜索？]]

- [[研究前沿/模型自进化/01-论文原文与精读/atpo-tree-sampling/精读|一个算法想法被单次坏实现掩盖时，树形采样能否提供更可靠训练信号？]]

- [[研究前沿/模型自进化/01-论文原文与精读/veriloop/精读|自动研究报告的数字和结论怎样绑定到可审计的原始实验？]]

- [[研究前沿/模型自进化/01-论文原文与精读/recursive-self-training-objectives/精读|只训练成功轨迹为何仍会崩塌，失败 checkpoint 的数据是否仍有价值？]]

- [[研究前沿/模型自进化/01-论文原文与精读/llm-genetic-feature-engineering/精读|特征搜索能否避免每次都由 LLM 重写整套程序？]]

- [[研究前沿/模型自进化/01-论文原文与精读/sealedloop/精读|模型自评提升是判分器被利用，还是目标环境迁移失败？]]

- [[研究前沿/模型自进化/01-论文原文与精读/transharness/精读|研究经验怎样转成跨任务可用的执行提示而不固化源任务答案？]]

- [[研究前沿/模型自进化/01-论文原文与精读/coding-agents-aad-evaluation/精读|编码 Agent 的自动算法优化收益是否超过成熟求解器的简单调参？]]

- [[研究前沿/模型自进化/01-论文原文与精读/aad-centre-bias/精读|自动发现的收益是否只在基准特有的位置/尺度条件下成立？]]

- [[研究前沿/模型自进化/01-论文原文与精读/crafts/精读|排序失败究竟应补知识、改检索，还是训练模型如何使用检索到的经验？]]

- [[研究前沿/模型自进化/01-论文原文与精读/forgetting-geometry/精读|低分是学不会新任务，还是学会后丢了旧任务？表示与分类头谁先失配？]]

- [[研究前沿/模型自进化/01-论文原文与精读/fedgrit/精读|历史梯度过时且客户端数据不同，如何降低新任务更新对旧任务的干扰？]]

- [[研究前沿/模型自进化/01-论文原文与精读/lbr-causal-exploration/精读|自动生成特征可以利用实验结果，但怎样不破坏干预效应估计？]]

- [[研究前沿/模型自进化/01-论文原文与精读/opus-selective-reuse/精读|冻结模块库在新任务上有用，收益究竟来自哪个旧任务，还是仅仅参数更多？]]

- [[研究前沿/模型自进化/01-论文原文与精读/local-first-rsi/精读|本地自动修改提示词时，验证器和记忆分别解决什么问题？]]

- [[研究前沿/模型自进化/01-论文原文与精读/self-play-parent-memory/精读|只按当前通过率挑局部题目，是否会永远在相同知识区域打转？]]

- [[研究前沿/模型自进化/01-论文原文与精读/reverse-selftraining-compensation/精读|自训练后沿反方向移动为何有时有用；仅知道采样器偏向高密度区域足够吗？]]

- [[研究前沿/模型自进化/01-论文原文与精读/firegate-certified-updates/精读|能否在训练更新前，就给旧场景的行为改变范围一个可检验上界？]]

- [[研究前沿/模型自进化/01-论文原文与精读/callm-prototype-routing/精读|任务数量增加时，可否用轻量路由管理独立适配器并允许近似任务共享？]]

- [[研究前沿/模型自进化/01-论文原文与精读/keeplora-plus-plus/精读|预训练知识、已学任务与新任务学习之间，能否分别控制更新方向和幅度？]]

- [[研究前沿/模型自进化/01-论文原文与精读/AnytimePACBayes/精读|AnytimePACBayes｜反复挑选模型并随时停止，风险上界怎样仍然可信？]]

- [[研究前沿/模型自进化/01-论文原文与精读/DistilledTrustRepair/精读|原蒸馏数据不可得时，代理数据估计的局部曲率能否约束偏好修复，同时保留学生已有能力？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CFA/精读|单域继续训练时，没有完整旧任务数据，怎样约束最差旧能力退化，并检验随机锚点是否真的替代了真实回放？]]

- [[研究前沿/模型自进化/01-论文原文与精读/scope-semantic-interface/精读|持续更新推荐模型时，表示更适应新数据，是否值得让大量历史序列和线上接口一起改写？]]

- [[研究前沿/模型自进化/01-论文原文与精读/coretab-weight-programming/精读|小表格网络的瓶颈是否来自梯度优化找到的解，而非其表示能力；代理能否直接编写更合适的规则权重？]]

- [[研究前沿/模型自进化/01-论文原文与精读/adloop/精读|失败反馈怎样落到稳定、可操作的数据重建单元，而不把测试样本直接回流训练？]]

- [[研究前沿/模型自进化/01-论文原文与精读/greedy-evaluation-noise/精读|新版本修复的案例，究竟来自模型改进还是批处理、硬件、缓存与评分器的重复运行差异？]]

- [[研究前沿/模型自进化/01-论文原文与精读/cold-start-evaluation/精读|评测标签很少时，哪些信息能预测尚未运行的模型-题目结果，哪些提升只是额外共享标签带来的？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ahrms/精读|分组标签需要成组获取时，何时已有足够证据选择一个稳健模型，而不是继续购买全部评价标签？]]

- [[研究前沿/模型自进化/01-论文原文与精读/can-we-skip-validation/精读|便宜的训练内复杂度、平坦度或代理分数能否替代独立验证，且真的更省模型搜索总成本？]]

- [[研究前沿/模型自进化/01-论文原文与精读/演化记忆归因与回归账本/精读|如何判断记忆更新真修复了问题，而不是重跑噪声，并防止改好旧错题却破坏原本正确问题？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SRT持久行为合约/精读|如何阻止技能库演化每次重写自己的验收标准，从而掩盖原有行为能力的退化？]]

- [[研究前沿/模型自进化/01-论文原文与精读/EvalOpt评估器演化/精读|开放任务只有昂贵人类偏好时，如何改进评估程序，并避免短期反馈导致频繁丢弃有潜力的方向？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TS-RSI收益归因审计/精读|自动研究的改进来自发现了好结构，还是多轮反思本身？]]

- [[研究前沿/模型自进化/01-论文原文与精读/PoTAS混合embedding尾部分数对齐/精读|异构embedding升级期间，如何避免合并排序偏向分数天然更高的一侧？]]

- [[研究前沿/模型自进化/01-论文原文与精读/MESH假设驱动研究预算/精读|首次实现失败时，研究循环该继续一个机制方向还是换方向？]]

- [[研究前沿/模型自进化/01-论文原文与精读/VideoCoEvo诊断策略协同演化/精读|错误类型随模型流程变化时，如何判断诊断策略也应更新？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ReBranch失败轨迹回溯分支/精读|当整条轨迹全失败且终局奖励无区分时，如何从失败经验产生额外可比较训练信号？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TIERFLOW异构精度持续更新/精读|跨硬件与精度的在线学习，如何同时控制行为策略错配、更新流量与版本滞后？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TableLoop可解释特征量表演化/精读|怎样把非结构化数据转换成对目标预测有用而可检查的表格特征？]]

- [[研究前沿/模型自进化/01-论文原文与精读/REI与SPOD方法族多样性/精读|自动研究的候选文字仍多样但实际方法集中时，如何保留长尾改进方向？]]

- [[研究前沿/模型自进化/01-论文原文与精读/OPSE无外部数据问题提示自蒸馏/精读|无额外训练标签时，能否把模型自身hint带来的条件优势转回无hint学生？]]

- [[研究前沿/模型自进化/01-论文原文与精读/RISE-DMD黑盒奖励转蒸馏场/精读|黑盒终局奖励如何成为确定性少步生成模型的密集训练信号？]]

- [[研究前沿/模型自进化/01-论文原文与精读/持续编排策略冲击基准/精读|agent学会重复工作流后，能否在规则变更时保留有用经验并停止旧动作？]]

- [[研究前沿/模型自进化/01-论文原文与精读/GroupEvolution可核验同行评审/精读|多agent科学研究怎样防止错误中间结论进入共享知识库并不断被引用？]]

- [[研究前沿/模型自进化/01-论文原文与精读/PRECEPT可追溯原则演化/精读|如何把一次修复变成跨任务可用的规则，同时避免规则太泛或拒绝正常输入？]]

- [[研究前沿/模型自进化/01-论文原文与精读/迭代评估分辨率盲区/精读|模型微调后proxy好看但真实能力下降，怎样建立有分辨率的验收？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SportsAgent双循环证据迭代/精读|真实系统的错误反馈如何分别进入参数训练与规则/技能更新？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ImproveAnyTask可验证错误与梯度探针/精读|自动后训练如何选择当前checkpoint真正需要的改造，并提前识别旧能力干扰？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TemporalConditioningRoutes/精读|日历变化改变事件含义、历史相关性或基础风险时，应在模型哪一层加入时间？]]

- [[研究前沿/模型自进化/01-论文原文与精读/EndogenousForgettingReplay/精读|奖励持续上升时，哪些已获得能力正在被当前采样分布抛弃？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TASKMemory/精读|正确记忆已存储时，如何同时减少不采用新事实与把新事实错用于邻居的问题？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CPMOPD/精读|多个专家的平均分布会互相抵消时，能否按token选择可迁移监督并跳过冲突？]]

- [[研究前沿/模型自进化/01-论文原文与精读/KiRA-门控收益与Kronecker适配/精读|模型小步自进化中，输入门控是否真比同参数常量门控更有效]]

- [[研究前沿/模型自进化/01-论文原文与精读/SpectralForgetting-保护谱边缘与优化器更新/精读|模型日更或跨场景适配时，能否只保护旧知识依赖的少数参数方向]]

- [[研究前沿/模型自进化/01-论文原文与精读/PROUD-稳定接口上的收益漂移子空间/精读|冻结骨干的小步更新，能否同时利用当前梯度和历史特征统计保护旧能力]]

- [[研究前沿/模型自进化/01-论文原文与精读/HeadSparseRL-按梯度选头与跨任务分配/精读|序列模型或策略模型持续更新时，能否只改任务有效且少伤旧任务的注意力头]]

- [[研究前沿/模型自进化/01-论文原文与精读/PureLoRAPlus-专家能力与路由校准分开验证/精读|独立专家的能力与路由权重，哪个限制了多任务收益？]]

- [[研究前沿/模型自进化/01-论文原文与精读/PONIX-批内一致性驱动的专家扩容/精读|没有任务ID时，何时复用旧专家、何时新增专家？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CREST-路由误差与专家容量的受控拆分/精读|持续学习变差，是专家能力不足还是样本被送错专家？]]
<!-- 自动索引结束 -->

<!-- 全库方法索引开始 -->
[[研究前沿/模型自进化/存量论文分层索引|按主读、储备与待核验找资料]]

- [[研究前沿/uplift模型迭代/01-论文原文与精读/AdaptiveFalsification/精读|Adaptive Experimentation Can Hide Model Error:Detection Limits and Falsification Budget]]
- [[研究前沿/动态等待与匹配决策/01-论文原文与精读/DFQI/精读|DFQI · 把相邻市场样本纳入每一次动作价值更新]]
- [[模型迭代研究知识库/50_持续学习/KuaiRecV2_动态候选池与逐日回测|新视频每天进场，今天学到的模型还记得上周吗？]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/PtOGtO/精读|Contextual Decision Making: Predictive or Generative]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/RAN-SCM/精读|From Confounding to Counterfactuals: A Cross-Layer Causal Model for RAN Scheduling]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/VAER/精读|Causal Machine Learning for Multilevel Studies with Unmeasured Cluster-Level Covariates via Variational Autoencoders]]
- [[研究前沿/动态等待与匹配决策/01-论文原文与精读/ForeSpark/精读|ForeSpark: Joint Draft and Verification Budget Scheduling for Parallel Speculative Decoding]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/TransferQ/精读|哪些历史任务值得借，哪些动作值得信]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/MediPFN/精读|MediPFN: Amortized In-Context Nuisance Learning and Inference for Causal Mediation Analysis]]
- [[研究前沿/动态等待与匹配决策/01-论文原文与精读/DepthPortfolio/精读|Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/ActionMapLibrary/精读|执行接口变化后，从观测找回指令的实际含义]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/AdaptiveTestRisk/精读|升级观测强度，能比固定在某个时刻升级省多少？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/FADO/精读|FADO: Learning Causal Explanations with Prior-Fitted Networks]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/RolloutProbe/精读|多步预测会不会悄悄丢掉决定终态的信号]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/FastSlowRetention/精读|状态突变时快速纠错，暂时无观测时保留持续变化]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/ExternalControlTRACE/精读|用历史试验预测新对照组，何时应放弃借数]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/LEOSIL/精读|多个历史策略的质量不同，怎样避免把坏动作也当成专家样本？]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/TargetValidatedTransfer/精读|该冻结旧表示、让它适配，还是退回只用目标数据训练的模型？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2603.13662/精读|不在每个 bootstrap 样本重训核模型，会损失多少区间覆盖？]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/arXiv-2611.18814/精读|两个环境的预测关系不同，怎样用可控惩罚换取跨环境稳定性？]]
- [[2026推荐系统论文地图/论文/P8_评估研发与推荐Agent/ATLAS_2608_30685|ATLAS · 把助手答错的原因写进奖励后，行为是否真的改善]]
- [[2026推荐系统论文地图/论文/P8_评估研发与推荐Agent/GPBM_amazon_gpbm|GPBM · 新排序策略的离线估值能否少犯方向性错误]]
- [[2026推荐系统论文地图/论文/P8_评估研发与推荐Agent/NOVA_2606_27243|NOVA · 昂贵的训练轮次能否更多花在有希望的架构上]]
- [[2026推荐系统论文地图/论文/P8_评估研发与推荐Agent/SimRec_2611_15426|SimRec · 多轮推荐助手该追问还是换一次检索]]
- [[2026推荐系统论文地图/论文/P8_评估研发与推荐Agent/Spotify_Agent_2609_30297|Spotify Agent · 多轮助手出错时该调整提示、工具还是产品能力]]
- [[模型反馈与特征发现/论文笔记/AI-Feynman-2|AI Feynman 2.0: Pareto-optimal symbolic regression exploiting graph modularity]]
- [[模型反馈与特征发现/论文笔记/Anchor-Regression|Anchor regression: Heterogeneous data meet causality]]
- [[模型反馈与特征发现/论文笔记/AutoCross|AutoCross: Automatic Feature Crossing for Tabular Data in Real-World Applications]]
- [[模型反馈与特征发现/论文笔记/AutoFE-Usability|How Usable is Automated Feature Engineering for Tabular Data?]]
- [[模型反馈与特征发现/论文笔记/AutoLearn|AutoLearn — Automated Feature Generation and Selection]]
- [[模型反馈与特征发现/论文笔记/AutoMAN|Learned Feature Importance Scores for Automated Feature Engineering]]
- [[模型反馈与特征发现/论文笔记/CAAFE|Large Language Models for Automated Data Science: Introducing CAAFE for Context-Aware Automated Feature Engineering]]
- [[模型反馈与特征发现/论文笔记/CARTE|CARTE: Pretraining and Transfer for Tabular Learning]]
- [[模型反馈与特征发现/论文笔记/CMIM|Fast Binary Feature Selection with Conditional Mutual Information]]
- [[模型反馈与特征发现/论文笔记/CRAFTER|When Do Corrective Features Help? An Agent for Corrective Feature Discovery on Black-Box Forecasters]]
- [[模型反馈与特征发现/论文笔记/CoFEH|CoFEH: LLM-driven Feature Engineering Empowered by Collaborative Bayesian Hyperparameter Optimization]]
- [[模型反馈与特征发现/论文笔记/Cognito|Cognito: Automated Feature Engineering for Supervised Learning]]
- [[模型反馈与特征发现/论文笔记/Concrete-Autoencoders|Concrete Autoencoders: Differentiable Feature Selection and Reconstruction]]
- [[模型反馈与特征发现/论文笔记/Deep-Feature-Synthesis|Deep Feature Synthesis: Towards Automating Data Science Endeavors]]
- [[模型反馈与特征发现/论文笔记/Deep-Symbolic-Regression|Deep symbolic regression: Recovering mathematical expressions from data via risk-seeking policy gradients]]
- [[模型反馈与特征发现/论文笔记/EFE|Evolutionary Feature Engineering for Structured Data]]
- [[模型反馈与特征发现/论文笔记/ELATE|ELATE: Evolutionary Language model for Automated Time-series Engineering]]
- [[模型反馈与特征发现/论文笔记/Evolving-Rubric-Features|Evolving LLM-Generated Features for Interpretable Classification]]
- [[模型反馈与特征发现/论文笔记/ExploreKit|ExploreKit: Automatic Feature Generation and Selection]]
- [[模型反馈与特征发现/论文笔记/FAMOSE|FAMOSE: A ReAct Approach to Automated Feature Discovery]]
- [[模型反馈与特征发现/论文笔记/FEAML|The Semantic Architect: How FEAML Bridges Structured Data and LLMs for Multi-Label Tasks]]
- [[模型反馈与特征发现/论文笔记/FEAT|Learning concise representations for regression by evolving networks of trees]]
- [[模型反馈与特征发现/论文笔记/FeRG-LLM|FeRG-LLM: Feature Engineering by Reason Generation Large Language Models]]
- [[模型反馈与特征发现/论文笔记/FeatEng|Can Models Help Us Create Better Models? Evaluating LLMs as Data Scientists]]
- [[模型反馈与特征发现/论文笔记/FeatLLM|Large Language Models Can Automatically Engineer Features for Few-Shot Tabular Learning]]
- [[模型反馈与特征发现/论文笔记/From-Prompts-to-Trees|From Prompts to Trees: Effective LLM-Guided Tree Generation for Few-Shot Tabular Classification]]
- [[模型反馈与特征发现/论文笔记/GELFE|Automated Feature Engineering for Automated Machine Learning (GELFE)]]
- [[模型反馈与特征发现/论文笔记/Graph-Driven-Multi-Agent-RL|Collaborative Multi-Agent Reinforcement Learning for Automated Feature Transformation with Graph-Driven Path Optimization]]
- [[模型反馈与特征发现/论文笔记/Human-LLM|Human-LLM Collaborative Feature Engineering for Tabular Data]]
- [[模型反馈与特征发现/论文笔记/IIFE|IIFE: Interaction Information Based Automated Feature Engineering]]
- [[模型反馈与特征发现/论文笔记/IRM-反例|Does Invariant Risk Minimization Capture Invariance?]]
- [[模型反馈与特征发现/论文笔记/IRM|Invariant Risk Minimization]]
- [[模型反馈与特征发现/论文笔记/Invariant-Causal-Prediction|Causal inference by using invariant prediction: identification and confidence intervals]]
- [[模型反馈与特征发现/论文笔记/KnowFeat|KnowFeat: Knowledge-Guided Feature Engineering via LLM Agents]]
- [[模型反馈与特征发现/论文笔记/L0-Regularization|Learning Sparse Neural Networks through L0 Regularization]]
- [[模型反馈与特征发现/论文笔记/LATTEArena|LATTEArena: An Evaluation Framework for LLM-powered Tabular Feature Engineering (Extended Version)]]
- [[模型反馈与特征发现/论文笔记/LFE|Learning Feature Engineering for Classification]]
- [[模型反馈与特征发现/论文笔记/LLMFE|LLM-FE: Automated Feature Engineering for Tabular Data with LLMs as Evolutionary Optimizers]]
- [[模型反馈与特征发现/论文笔记/Ladder|The Ladder: A Reliable Leaderboard for Machine Learning Competitions]]
- [[模型反馈与特征发现/论文笔记/MACFE|MACFE: A Meta-learning and Causality Based Feature Engineering Framework]]
- [[模型反馈与特征发现/论文笔记/MALMAS|Memory-Augmented LLM-based Multi-Agent System for Automated Feature Generation on Tabular Data]]
- [[模型反馈与特征发现/论文笔记/MAP-Elites-Feature-Selection|Map-Elites Algorithm for Features Selection Problem]]
- [[模型反馈与特征发现/论文笔记/MSDPO|Optimizing Reasoning LLMs for Automated Feature Engineering via Multi-Stage Direct Preference Optimization]]
- [[模型反馈与特征发现/论文笔记/MedFeat|MedFeat: Model-Aware and Explainability-Driven Feature Engineering with LLMs for Clinical Tabular Prediction]]
- [[模型反馈与特征发现/论文笔记/Multi-level-Diagnosis|Multi-level Diagnosis and Evaluation for Robust Tabular Feature Engineering with Large Language Models]]
- [[模型反馈与特征发现/论文笔记/Neural-Feature-Search|Neural Feature Search: A Neural Architecture for Automated Feature Engineering]]
- [[模型反馈与特征发现/论文笔记/OCTree|Optimized Feature Generation for Tabular Data via LLMs with Decision Tree Reasoning]]
- [[模型反馈与特征发现/论文笔记/OpenFE|OpenFE: Automated Feature Generation with Expert-level Performance]]
- [[模型反馈与特征发现/论文笔记/PIFE|PIFE: Progressive Insight Driven Feature Engineering via Multimodal Reasoning]]
- [[模型反馈与特征发现/论文笔记/PromptFE|PromptFE: Automated Feature Engineering by Prompting]]
- [[模型反馈与特征发现/论文笔记/PySR|Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl]]
- [[模型反馈与特征发现/论文笔记/RLFE-2018|Feature Engineering for Predictive Modeling using Reinforcement Learning]]
- [[模型反馈与特征发现/论文笔记/RelAgent|RelAgent: LLM Agents as Data Scientists for Relational Learning]]
- [[模型反馈与特征发现/论文笔记/Reusable-Holdout|The reusable holdout: Preserving validity in adaptive data analysis]]
- [[模型反馈与特征发现/论文笔记/Rogue-One|Knowledge-Informed Automatic Feature Extraction via Collaborative Large Language Model Agents]]
- [[模型反馈与特征发现/论文笔记/SAFE|SAFE: Scalable Automatic Feature Engineering Framework for Industrial Tasks]]
- [[模型反馈与特征发现/论文笔记/SAGE|Understanding Global Feature Contributions With Additive Importance Measures]]
- [[模型反馈与特征发现/论文笔记/SCOPE-FE|SCOPE-FE: Structured Control of Operator and Pairwise Exploration for Feature Engineering via Quality-Aware Candidate-Space Reduction]]
- [[模型反馈与特征发现/论文笔记/SHAP-表示敏感性|SHAP-based Explanations are Sensitive to Feature Representation]]
- [[模型反馈与特征发现/论文笔记/SIGMA|SIGMA: SHAP-Guided Implicit-Trajectory Generation for Metadata-Free LLM-Based AutoFE]]
- [[模型反馈与特征发现/论文笔记/STG|Feature Selection using Stochastic Gates]]
- [[模型反馈与特征发现/论文笔记/STUNT|STUNT: Few-shot Tabular Learning with Self-generated Tasks from Unlabeled Tables]]
- [[模型反馈与特征发现/论文笔记/Semantic-Guided-RL|A Report on Semantic-Guided RL for Interpretable Feature Engineering]]
- [[模型反馈与特征发现/论文笔记/Shapley-Taylor|The Shapley Taylor Interaction Index]]
- [[模型反馈与特征发现/论文笔记/Stability-Selection|Stability selection]]
- [[模型反馈与特征发现/论文笔记/SymboLLM-FE|SymboLLM-FE: LLM-Accelerated Symbolic Regression for Automated Feature Engineering on Tabular Data]]
- [[模型反馈与特征发现/论文笔记/TFM-是否仍需特征工程|Do Tabular Foundation Models Still Need Feature Engineering?]]
- [[模型反馈与特征发现/论文笔记/TabPFN|Accurate predictions on small data with a tabular foundation model (TabPFN)]]
- [[模型反馈与特征发现/论文笔记/TabPrep|TabPrep: Closing the Feature Engineering Gap in Tabular Benchmarks]]
- [[模型反馈与特征发现/论文笔记/Text-and-Tabular|LLMs as Feature Engineers for Text-and-Tabular Prediction]]
- [[模型反馈与特征发现/论文笔记/TopoFE|Adaptive Graph-of-Islands Evolution for Automatic Feature Engineering with LLMs (TopoFE)]]
- [[模型反馈与特征发现/论文笔记/Toward-Optimal-Feature-Selection|Toward Optimal Feature Selection]]
- [[模型反馈与特征发现/论文笔记/TransTab|TransTab: Learning Transferable Tabular Transformers Across Tables]]
- [[模型反馈与特征发现/论文笔记/XTab|XTab: Cross-table Pretraining for Tabular Transformers]]
- [[模型反馈与特征发现/论文笔记/auto-sklearn|Efficient and Robust Automated Machine Learning (auto-sklearn)]]
- [[模型反馈与特征发现/论文笔记/autofeat|The autofeat Python Library for Automated Feature Engineering and Selection]]
- [[模型反馈与特征发现/论文笔记/mRMR|Feature selection based on mutual information: criteria of max-dependency, max-relevance, and min-redundancy]]
- [[模型反馈与特征发现/论文笔记/条件互信息选择框架|Conditional Likelihood Maximisation: A Unifying Framework for Information Theoretic Feature Selection]]
- [[模型反馈与特征发现/论文笔记/模型选择过拟合|On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation]]
- [[模型迭代研究知识库/10_训练动力学/JNSP_多任务模型合并与负迁移|合并多个任务模型时，去掉冲突方向会连同有用信号一起删掉吗？]]
- [[模型迭代研究知识库/50_持续学习/C01_TRACER_语义先验与兴趣更新|TRACER：语义增强为什么可能阻碍兴趣更新]]
- [[模型迭代研究知识库/50_持续学习/C02_OptimizationReadiness_可塑性诊断|Optimization Readiness：模型还能从新数据学到多少]]
<!-- 全库方法索引结束 -->
