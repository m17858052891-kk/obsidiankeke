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

- [[研究前沿/模型自进化/01-论文原文与精读/MAEM/精读|持续专家库怎样控制容量并保留历史能力？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ISA-Distill/精读|知道答案的教师是否会错误惩罚学生必要的检索动作？]]

- [[研究前沿/模型自进化/01-论文原文与精读/FrontierSD/精读|自动研究agent失败后，在哪一步增加监督最划算？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ADAPT-Misevolution/精读|怎样检验自进化的监控信号是否真的对应验收目标，而不是结构或调用次数变化？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CritiqueWheel/精读|能否把部署后可知的失败原因变成训练监督，同时避免学生依赖在线不可见的信息？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CogArch/精读|自进化之后是候选本身变好了，还是选择器更会挑？记忆是否在固定问题上引入干扰？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ActiveSamplingChangePoint/精读|模型监控的人工或标注预算有限时，优先观测哪些流才能尽快发现变化？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ECR-LoRA/精读|共享知识怎样继续吸收新任务，同时保留任务特有修正？]]

- [[研究前沿/模型自进化/01-论文原文与精读/GoodHypothesisSelection/精读|有多个可采样、可算密度的模型时，怎样节约独立验证样本？]]

- [[研究前沿/模型自进化/01-论文原文与精读/RouteThenRefine/精读|持续学习中，改进专家表示后是否还需要重配分类头，路由该不该跟着更新？]]

- [[研究前沿/模型自进化/01-论文原文与精读/EmbodiEvo/精读|持续学习的实验或执行记忆怎样可组合，又怎样在修订后保持前置条件一致？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TraffiCL/精读|反复出现的分布应新建专家还是复用，保留机制会不会干扰新状态？]]

- [[研究前沿/模型自进化/01-论文原文与精读/Photon/精读|低成本在线适配的收益有多少来自反馈与缓存，反馈错一次会被复用多少次？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ARFAResidualRouting/精读|复杂研究/代码工作流的模型升级应看什么可核验信号？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SelfModificationMatchedBudgets/精读|允许研究器修改自己是否比固定研究器带来额外收益？]]

- [[研究前沿/模型自进化/01-论文原文与精读/EWC-IA3/精读|同一种防遗忘正则在不同适配器参数化上是否效果不同？]]

- [[研究前沿/模型自进化/01-论文原文与精读/VerifiedKernelMemoryScaling/精读|自动研究的案例库怎样挑示例，且不靠更长上下文掩盖成本？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TRACEECG/精读|标签逐步到达时，怎样更新预测器并判断收益来自表示还是工作点？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SLED-LoRA/精读|持续训练应复用哪个专家，何时增加容量？]]

- [[研究前沿/模型自进化/01-论文原文与精读/OccRoute/精读|新批次是旧状态重现，还是需要新模型容量？]]

- [[研究前沿/模型自进化/01-论文原文与精读/FrozenRouterViews/精读|专家本身有效但路由错误是否抵消了适配增益？]]

- [[研究前沿/模型自进化/01-论文原文与精读/MOSAIC/精读|相似任务是否一定应该共享专家？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CaliPath/精读|持续学习中能否抑制背景干扰，同时保留区分目标的方向？]]

- [[研究前沿/模型自进化/01-论文原文与精读/RSInfer/精读|热更新测试通过是否足以认定研究改动可复现？]]

- [[研究前沿/模型自进化/01-论文原文与精读/StageGateRSI/精读|模型研究流水线的改进是真实能力变化还是前序输出/阈值漂移？]]

- [[研究前沿/模型自进化/01-论文原文与精读/WaitingForGodel/精读|自进化后的研究器是否更会提出改动，还是只是被改模型更强？]]

- [[研究前沿/模型自进化/01-论文原文与精读/MixingExpertiseConfidence/精读|专家温度改变的是概率分布还是样本权重，论文效果究竟对应哪一个实现？｜证据待核]]

- [[研究前沿/模型自进化/01-论文原文与精读/Proteus/精读|检索器自身遗忘时，如何路由到历史适配器？]]

- [[研究前沿/模型自进化/01-论文原文与精读/DistractionIF/精读|扩模型或加强推理，是否会更容易跟随参考材料中的无关指令？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ProceduralMemoryDistillation/精读|经验记忆应留在检索库，还是能改善后续无需记忆的模型？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ConflictGuide/精读|总指标接近时，怎样识别同时改善两种冲突行为的改动？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ECGRSI/精读|定向补困难样本，怎样防止越来越偏且缺少真实收益？]]

- [[研究前沿/模型自进化/01-论文原文与精读/WebVibe/精读|自动生成训练题时，怎样让题目条件与真实可执行结果一致？]]

- [[研究前沿/模型自进化/01-论文原文与精读/PVBoost/精读|无标签检测提升主要来自排序还是阈值？]]

- [[研究前沿/模型自进化/01-论文原文与精读/PreVision/精读|辅助预测任务很准，为什么未必提高实际任务成功？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SpikeRSI/精读|短实验排序不准时，自动研究流程该怎样改进自身？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SWEBP/精读|冻结表示下，异方差与小类噪声能否用解析分类器处理？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SWO/精读|自动实验反复改错位置时，怎样把错误定位与代码改动连接起来？]]

- [[研究前沿/模型自进化/01-论文原文与精读/UPO/精读|模型反馈太多时，按失败模式审阅能否减少标注而保留有效改动？]]

- [[研究前沿/模型自进化/01-论文原文与精读/BRaiNEditing/精读|模型局部编辑怎样量化写入不足与对原功能的破坏？]]

- [[研究前沿/模型自进化/01-论文原文与精读/EvolvingBeliefMemory/精读|自动研究的经验怎样避免把一次推断永久当成事实？]]

- [[研究前沿/模型自进化/01-论文原文与精读/QuLoRA/精读|冻结所有旧adapter是否阻断后续知识反向迁移？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CoEvoRSI/精读|同时更新模型和运行框架时，哪些失败应该交给哪一侧？]]

- [[研究前沿/模型自进化/01-论文原文与精读/TPSDA/精读|持续学习保住旧类别准确率后，是否仍遗忘预训练的跨域泛化？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CARPO/精读|自动研究奖励里，过程看起来一致能否压过真实结果错误？]]

- [[研究前沿/模型自进化/01-论文原文与精读/LIMBO/精读|自动提出的解释怎样接受数据反驳，而不是直接作为优化事实？]]

- [[研究前沿/模型自进化/01-论文原文与精读/PAIRS/精读|发生动力学漂移时，应拟合下一状态，还是直接学习动作收益排序？]]

- [[研究前沿/模型自进化/01-论文原文与精读/EvidenceFlip/精读|评审器分数高，是否真的会随关键证据改变判断？]]

- [[研究前沿/模型自进化/01-论文原文与精读/HarnessAD/精读|怎样验证模型改判确实响应目标线索，而非一般编辑扰动？]]

- [[研究前沿/模型自进化/01-论文原文与精读/LRM/精读|没有历史原始样本时，怎样减少连续适配中的遗忘？]]

- [[研究前沿/模型自进化/01-论文原文与精读/Repo2Reproduce/精读|自动复现怎样避免把仓库默认值、冒烟测试和局部加速当论文结果？]]

- [[研究前沿/模型自进化/01-论文原文与精读/SCodeExperience/精读|自动研究记忆怎样区分已验证修复与自述经验？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CausalNarrative/精读|研究裁判能否区分反事实结论和证据不足？]]

- [[研究前沿/模型自进化/01-论文原文与精读/COREMAS/精读|压缩研究记忆时，怎样保留完成任务所需的整组证据？]]

- [[研究前沿/模型自进化/01-论文原文与精读/CORA/精读|减少无效干预，是否比每一步都调用昂贵改写器更有效？]]

- [[研究前沿/模型自进化/01-论文原文与精读/LatentFailureDiagnosis/精读|预测误差或可解码性不错，为什么决策仍失败？]]

- [[研究前沿/模型自进化/01-论文原文与精读/RouteDumb/精读|复杂增量模块的收益是否只是任务路由更好？]]

- [[研究前沿/模型自进化/01-论文原文与精读/MinRSIStability/精读|自进化看起来不断变强时，哪些信号能暴露策略退化？]]

- [[研究前沿/模型自进化/01-论文原文与精读/ContextBoundArtifacts/精读|自动研究经验在跨任务合并后，怎样防止无依据地扩大适用范围？]]

- [[研究前沿/模型自进化/01-论文原文与精读/AOPSI/精读|失败状态没有专家示范时，辅助重试是否比多次原样重试更有效？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CoherenceProjection/精读|无标签自改进能否有可靠边界，怎样避免只是变得一致地错误？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AnytimeEvolutionStopping/精读|自动研究停滞时如何减少无效试验与后期过拟合？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ComponentRepairAudit/精读|策略改动失败，是目标对象错、更新错，还是二者不匹配？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SimulatorRankPreservation/精读|自动研究在拟合模拟器里选出的最佳估计器，是否只是偏爱模拟器同族模型？]]
- [[研究前沿/模型自进化/01-论文原文与精读/KrumOrchestration/精读|如何让自动实验只重跑代码、环境或状态发生变化的任务？]]
- [[研究前沿/模型自进化/01-论文原文与精读/NOVA/精读|自动研究怎样保留失败证据、复用有效改动，并在固定评估与算力预算下比较？]]
- [[研究前沿/模型自进化/01-论文原文与精读/HumanGovernedRSIHarness/精读|自动实验长期迭代时，如何避免验证集边界变化让模型排名失真？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ReAgent/精读|自生成数据如何针对学生的真实短板？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AutoResearchArena/精读|自动研究的分数、实验记录和最终代码是否真正闭环？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AnydevAuto/精读|怎样改进自动优化器又不放松原来的交付要求？]]
- [[研究前沿/模型自进化/01-论文原文与精读/RSI4SBench/精读|自进化提升来自更好的任务解法，还是改进器自身真的变强？]]
- [[研究前沿/模型自进化/01-论文原文与精读/IterativePromptDistillation/精读|提示搜索的能力能否低成本沉淀到参数而不增加部署提示？]]
- [[研究前沿/模型自进化/01-论文原文与精读/JudgeFolio/精读|多评判器投票怎样避免重复计算相同错误，并在少标注时稳定选权重？]]
- [[研究前沿/模型自进化/01-论文原文与精读/DRAFT/精读|怎样在递归序列增强中控制头部集中，并降低生成和筛选成本？]]
- [[研究前沿/模型自进化/01-论文原文与精读/Armil/精读|自动加速如果继承了错误基线，如何仍允许正确修复进入？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ADAGE/精读|ADAGE｜模型设计与经验的共同演化]]
- [[研究前沿/模型自进化/01-论文原文与精读/RSIR/精读|不依赖更强teacher的递归自训练，如何避免生成噪声逐轮放大？]]
- [[研究前沿/模型自进化/01-论文原文与精读/EvolutionaryContextSearch/精读|给自动研究代理的哪些文档、规则与技能，真的能提升任务成功率？]]
- [[研究前沿/模型自进化/01-论文原文与精读/TAILS/精读|增量任务局部可分、全局混淆时，能否用小历史特征修正表示？]]
- [[研究前沿/模型自进化/01-论文原文与精读/IMABO/精读|配置只能在请求上获得反馈时，怎样兼顾继续探索和少用差配置？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AutoLR/精读|从论文到模型修改再到实验，怎样防止噪声增益不断改写基线？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SelfImprovementDetectionGap/精读|模型已经变差时，自动迭代系统是否知道该启动修复？]]
- [[研究前沿/模型自进化/01-论文原文与精读/GatedRobotRSI/精读|自迭代改进来自新数据、准入门槛，还是自动提案本身？]]
- [[研究前沿/模型自进化/01-论文原文与精读/EGBO/精读|昂贵评价怎样复用，又怎样避免把相似候选的历史分数当真实新结果？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ReferenceOpenSetLabelShift/精读|无标签新流量中，怎样区分已有类别比例变化与新群体混入？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AutoModelX/精读|快速试验有收益，怎样确认模型迭代可在新的基线上保留？]]
- [[研究前沿/模型自进化/01-论文原文与精读/SearchPathology/精读|怎样知道自动模型迭代是在积累经验，还是重复尝试与无根据改动？]]
- [[研究前沿/模型自进化/01-论文原文与精读/PopEvo/精读|自动搜索应优先测共同难例、候选分歧，还是已经退化的场景？]]
- [[研究前沿/模型自进化/01-论文原文与精读/CF-AHD/精读|自动改模型或策略时，怎样知道哪一个局部决定值得修改？]]
- [[研究前沿/模型自进化/01-论文原文与精读/LabEvolve/精读|自动研究怎样根据可测失败原因提出改动，并限制噪声涨分晋级？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ForthAndBack/精读|自动实验代理怎样把失败变成可验证的技能修复，而非泛化反思？]]
- [[研究前沿/模型自进化/01-论文原文与精读/VR-WhitenLoRA/精读|无历史样本回放的增量适配，怎样保护低秩草图漏掉的高方差方向？]]
- [[研究前沿/模型自进化/01-论文原文与精读/ROSA/精读|新增阶段适配怎样保护旧阶段，又避免随机划分高估效果？]]
- [[研究前沿/模型自进化/01-论文原文与精读/RSI-Exam-1.0/精读|自动研究得到的分数提升能否在未见输入与更强起点上继续成立？]]
- [[研究前沿/模型自进化/01-论文原文与精读/TopoLearner/精读|有限可塑性预算应固定哪些投影、更新哪些投影？]]
- [[研究前沿/模型自进化/01-论文原文与精读/RetrospectiveVerifierDistillation/精读|候选越来越好时，选模器是否仍然漏选真正更好的方案？]]
- [[研究前沿/模型自进化/01-论文原文与精读/GuardedEvaluationPolicyRewriting/精读|自动研究应固定评估器，还是允许它优化评估预算分配？]]
- [[研究前沿/模型自进化/01-论文原文与精读/EvoUSR/精读|低标签场景怎样改进教师行为知识，而不是直接放大通用LLM的偏差？]]
- [[研究前沿/模型自进化/01-论文原文与精读/FROST/精读|新增类别样本少时，如何区分类别频次偏置与估计方差？]]
- [[研究前沿/模型自进化/01-论文原文与精读/AdaBFM/精读|无在线奖励时，怎样收集能改善当前任务的适应数据？]]
- [[研究前沿/模型自进化/01-论文原文与精读/PESCO-RSI/精读|多代自修改的显著性门槛与回归约束能否在完整实现中成立？｜证据待核]]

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
