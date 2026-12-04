# 模型自进化 · 可复用方法卡

[[研究前沿/模型自进化/README|方向入口]]

<!-- 自动索引开始 -->
### 最小采用单元与证据

- [[研究前沿/模型自进化/02-可复用方法卡/TemperatureNotKnowledge-核心机制与验证|TemperatureNotKnowledge｜自训练后更自信，是真的更会预测了吗？]]
- [[研究前沿/模型自进化/02-可复用方法卡/STABLE-核心机制与验证|STABLE｜增量更新时，固定正则系数是否足以控制遗忘？]]
- [[研究前沿/模型自进化/02-可复用方法卡/SciSelect-Gym-核心机制与验证|SciSelect-Gym｜自动实验推荐了五个方案，排第一的真的最好吗？]]
- [[研究前沿/模型自进化/02-可复用方法卡/KnowFeat-核心机制与验证|KnowFeat｜自动生成特征时，哪些门控必须由执行器实际检验？]]
- [[研究前沿/模型自进化/02-可复用方法卡/TabDAG-核心机制与验证|TabDAG｜怎样约束自动造特征，减少无效试验和时点泄漏？]]
- [[研究前沿/模型自进化/02-可复用方法卡/SIM-核心机制与验证|SIM｜自动实验跨轮记住失败，能提高下一轮选题质量吗？]]
- [[研究前沿/模型自进化/02-可复用方法卡/CawleyTalbot-核心机制与验证|CawleyTalbot｜自动迭代反复用验证集选最优改动，怎样识别虚高？]]
- [[研究前沿/模型自进化/02-可复用方法卡/HeldOutActionPlans-核心机制与验证|HeldOutActionPlans｜预测变准了，没见过的策略动作也能排对吗？]]
- [[研究前沿/模型自进化/02-可复用方法卡/MLE-Agents-核心机制与验证|MLE-Agents｜离线选模指标怎样先验证能否解释线上结果？]]
- [[研究前沿/模型自进化/02-可复用方法卡/Ladder-核心机制与验证|Ladder｜自动晋级时要给代理看每次终审的精确分数吗？]]
- [[研究前沿/模型自进化/02-可复用方法卡/CostAwareFeatureOptimization-核心机制与验证|CostAwareFeatureOptimization｜自动特征迭代怎样把单模型损失和全链路成本一起管？]]
- [[研究前沿/模型自进化/02-可复用方法卡/Pro2Agent-核心机制与验证|Pro2Agent｜自动研究怎样避免沿着同一模型思路不停碰运气？]]
- [[研究前沿/模型自进化/02-可复用方法卡/NetflixCumulativeHoldback-核心机制与验证|NetflixCumulativeHoldback｜怎样衡量连续多轮推荐更新的累计收益？]]
- [[研究前沿/模型自进化/02-可复用方法卡/GradSim-核心机制与验证|GradSim｜新样本只训练一部分时，怎样减少持续更新退化？]]
- [[研究前沿/模型自进化/02-可复用方法卡/SALVES-核心机制与验证|SALVES｜自动特征搜索能否借历史消融记录预测每个特征的边际价值？]]
- [[研究前沿/模型自进化/02-可复用方法卡/WeightCoding-核心机制与验证|WeightCoding｜能否只改已训练排序模型的小部分权重，快速验证并晋级？]]
- [[研究前沿/模型自进化/02-可复用方法卡/AutoresearchFolding-核心机制与验证|AutoresearchFolding｜自动研究能否保留失败经验而不让上下文变长？]]
- [[研究前沿/模型自进化/02-可复用方法卡/Continual-ThreeInterfaces-核心机制与验证|Continual-ThreeInterfaces｜连续更新后退化，发生在表示、读出头还是旧任务路由？]]
- [[研究前沿/模型自进化/02-可复用方法卡/ContinualDrive-核心机制与验证|ContinualDrive｜离线分数越来越好，持续更新是否可以照常晋级？]]
- [[研究前沿/模型自进化/02-可复用方法卡/RecurSciBench-核心机制与验证|RecurSciBench｜自动研究从旧实验学到的经验，到了全新任务族还有效吗？]]
- [[研究前沿/模型自进化/02-可复用方法卡/EvoLink-Bench-核心机制与验证|EvoLink-Bench｜模型自进化的收益来自保留产物，还是来自真正学到新流程？]]
- [[研究前沿/模型自进化/02-可复用方法卡/WeightRec-核心机制与验证|WeightRec｜用可撤销的参数补丁迭代序列模型，怎样防止短样本自我匹配？]]
- [[研究前沿/模型自进化/02-可复用方法卡/FINDER-核心机制与验证|FINDER｜从失败研究轨迹里学到什么，能在下一批任务里复用？]]
- [[研究前沿/模型自进化/02-可复用方法卡/UnmixDrift-核心机制与验证|UnmixDrift｜标签晚到时，能否只调影响预测的那部分分布偏移？]]

- [[研究前沿/模型自进化/02-可复用方法卡/MARS-机制与接入|MARS｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/shapevo-fe-机制与接入|shapevo-fe｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/lit-continual-learning-机制与接入|lit-continual-learning｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/sampler-replay-机制与接入|sampler-replay｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/winner-curse-hybridcert-机制与接入|winner-curse-hybridcert｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/branchcert-机制与接入|branchcert｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/tame-acceptance-机制与接入|tame-acceptance｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/measure-then-revise-机制与接入|measure-then-revise｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/atpo-tree-sampling-机制与接入|atpo-tree-sampling｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/veriloop-机制与接入|veriloop｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/recursive-self-training-objectives-机制与接入|recursive-self-training-objectives｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/llm-genetic-feature-engineering-机制与接入|llm-genetic-feature-engineering｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/sealedloop-机制与接入|sealedloop｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/transharness-机制与接入|transharness｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/coding-agents-aad-evaluation-机制与接入|coding-agents-aad-evaluation｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/aad-centre-bias-机制与接入|aad-centre-bias｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/crafts-机制与接入|crafts｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/forgetting-geometry-机制与接入|forgetting-geometry｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/fedgrit-机制与接入|fedgrit｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/lbr-causal-exploration-机制与接入|lbr-causal-exploration｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/opus-selective-reuse-机制与接入|opus-selective-reuse｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/local-first-rsi-机制与接入|local-first-rsi｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/self-play-parent-memory-机制与接入|self-play-parent-memory｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/reverse-selftraining-compensation-机制与接入|reverse-selftraining-compensation｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/firegate-certified-updates-机制与接入|firegate-certified-updates｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/callm-prototype-routing-机制与接入|callm-prototype-routing｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/keeplora-plus-plus-机制与接入|keeplora-plus-plus｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/AnytimePACBayes-机制与接入|AnytimePACBayes｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/DistilledTrustRepair-机制与接入|DistilledTrustRepair｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/CFA-机制与接入|CFA｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/scope-semantic-interface-机制与接入|scope-semantic-interface｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/coretab-weight-programming-机制与接入|coretab-weight-programming｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/adloop-机制与接入|adloop｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/greedy-evaluation-noise-机制与接入|greedy-evaluation-noise｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/cold-start-evaluation-机制与接入|cold-start-evaluation｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/ahrms-机制与接入|ahrms｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/can-we-skip-validation-机制与接入|can-we-skip-validation｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/演化记忆归因与回归账本-机制与接入|演化记忆归因与回归账本｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/SRT持久行为合约-机制与接入|SRT持久行为合约｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/EvalOpt评估器演化-机制与接入|EvalOpt评估器演化｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/TS-RSI收益归因审计-机制与接入|TS-RSI收益归因审计｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/PoTAS混合embedding尾部分数对齐-机制与接入|PoTAS混合embedding尾部分数对齐｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/MESH假设驱动研究预算-机制与接入|MESH假设驱动研究预算｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/VideoCoEvo诊断策略协同演化-机制与接入|VideoCoEvo诊断策略协同演化｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/ReBranch失败轨迹回溯分支-机制与接入|ReBranch失败轨迹回溯分支｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/TIERFLOW异构精度持续更新-机制与接入|TIERFLOW异构精度持续更新｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/TableLoop可解释特征量表演化-机制与接入|TableLoop可解释特征量表演化｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/REI与SPOD方法族多样性-机制与接入|REI与SPOD方法族多样性｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/OPSE无外部数据问题提示自蒸馏-机制与接入|OPSE无外部数据问题提示自蒸馏｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/RISE-DMD黑盒奖励转蒸馏场-机制与接入|RISE-DMD黑盒奖励转蒸馏场｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/持续编排策略冲击基准-机制与接入|持续编排策略冲击基准｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/GroupEvolution可核验同行评审-机制与接入|GroupEvolution可核验同行评审｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/PRECEPT可追溯原则演化-机制与接入|PRECEPT可追溯原则演化｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/迭代评估分辨率盲区-机制与接入|迭代评估分辨率盲区｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/SportsAgent双循环证据迭代-机制与接入|SportsAgent双循环证据迭代｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/ImproveAnyTask可验证错误与梯度探针-机制与接入|ImproveAnyTask可验证错误与梯度探针｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/TemporalConditioningRoutes-机制与接入|TemporalConditioningRoutes｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/EndogenousForgettingReplay-机制与接入|EndogenousForgettingReplay｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/TASKMemory-机制与接入|TASKMemory｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/CPMOPD-机制与接入|CPMOPD｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/KiRA-门控收益与Kronecker适配-机制与接入|KiRA-门控收益与Kronecker适配｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/SpectralForgetting-保护谱边缘与优化器更新-机制与接入|SpectralForgetting-保护谱边缘与优化器更新｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/PROUD-稳定接口上的收益漂移子空间-机制与接入|PROUD-稳定接口上的收益漂移子空间｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/HeadSparseRL-按梯度选头与跨任务分配-机制与接入|HeadSparseRL-按梯度选头与跨任务分配｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/PureLoRAPlus-专家能力与路由校准分开验证-机制与接入|PureLoRAPlus-专家能力与路由校准分开验证｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/PONIX-批内一致性驱动的专家扩容-机制与接入|PONIX-批内一致性驱动的专家扩容｜机制、依赖与证据]]

- [[研究前沿/模型自进化/02-可复用方法卡/CREST-路由误差与专家容量的受控拆分-机制与接入|CREST-路由误差与专家容量的受控拆分｜机制、依赖与证据]]
<!-- 自动索引结束 -->

<!-- 全库方法索引开始 -->
[[研究前沿/模型自进化/存量论文分层索引|按主读、储备与待核验找资料]]

- [[研究前沿/uplift模型迭代/02-可复用方法卡/按实验期限保留错设探测样本|按实验期限保留错设探测样本]]
- [[研究前沿/动态等待与匹配决策/02-可复用方法卡/DFQI-目标与源市场的 Bellman 联合回归|目标与源市场的 Bellman 联合回归]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/PtOGtO-scenario-interface|条件场景生成到等权随机优化]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/PtOGtO-convexity-audit|检查预测权重是否破坏下游优化结构]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/RAN-SCM-abduction-allocation|结构机制与个体残差共同驱动预算分配]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用群内残差的潜变量修正 R-learner 的两项辅助回归|用群内残差的潜变量修正 R-learner 的两项辅助回归]]
- [[研究前沿/动态等待与匹配决策/02-可复用方法卡/ForeSpark-joint-budget|按接受概率与实测批延迟联选两个阶段的预算]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/TransferQ-source-gate|先按目标记录选来源，再允许整组回退]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/TransferQ-supported-q|贝尔曼更新与选动作共用目标支持约束]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/固定间接效应点估计后学习标准化误差并对称化区间|固定间接效应点估计后学习标准化误差并对称化区间]]
- [[研究前沿/动态等待与匹配决策/02-可复用方法卡/DepthPortfolio-pool|不同候选来源值得在何时多取一次]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/ActionMapLibrary-read-store|从动作效应读数识别并记忆执行映射]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/AdaptiveTestRisk-按早期事件数决定是否追加观测|按早期事件数决定是否追加观测]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用已知因果图的干预标签训练整表特征效应估计器|用已知因果图的干预标签训练整表特征效应估计器]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/RolloutProbe-method|多步预测会不会悄悄丢掉决定终态的信号]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/FastSlowRetention-method|状态突变时快速纠错，暂时无观测时保留持续变化]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/ExternalControlTRACE-method|用历史试验预测新对照组，何时应放弃借数]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/LEOSIL-按来源区分示范质量并在成员稳定时停止重标|按来源区分示范质量并在成员稳定时停止重标]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/TargetValidatedTransfer-用独立目标样本决定是否启用适配分支|用独立目标样本决定是否启用适配分支]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/TargetValidatedTransfer-冻结源表示并训练目标域残差分支|冻结源表示并训练目标域残差分支]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/子样本拟合与固定贡献重采样|子样本拟合与固定贡献重采样]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/利用二阶矩差的跨环境风险正则化|利用二阶矩差的跨环境风险正则化]]
<!-- 全库方法索引结束 -->
