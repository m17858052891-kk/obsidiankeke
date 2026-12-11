# 训练目标与数据反馈 · 论文原文与精读

<!-- 自动索引开始 -->
### 方法、对照与适用边界

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SHIP/精读|SHIP｜单候选校准通过，筛选后真正放出的结果还可靠吗？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CARE-ReSee/精读|CARE-ReSee｜再获取一次信息的收益，能否直接监督到继续决策上？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/OSCAR/精读|OSCAR｜自动裁判的顺序偏置会被误认成可靠性吗？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CLXR/精读|CLXR｜哪些历史事件决定两个候选的相对顺序？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ECL/精读|ECL｜弱场景是否在缺证据时借用了头部任务捷径？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/LULR/精读|LULR｜已撤回 · 历史存档]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RideBench/精读|RideBench｜扩区域和换损失，哪个能改善外部冲击预测？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CoxReselection/精读|CoxReselection｜选完特征再计算区间，会低估选型不确定性吗？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RewardScaling/精读|RewardScaling｜优化代理奖励的力度如何随偏好样本数增加？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/InterferenceConformal/精读|InterferenceConformal｜有群体相互影响时，个体区间覆盖还成立吗？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/BudgetedAnnotationOPE/精读|BudgetedAnnotationOPE｜昂贵或有偏的反事实标注，怎样分配预算才有用？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DelayedOCO/精读|DelayedOCO｜反馈延迟不固定时，优化器能否同时适应损失曲率？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/COTTI/精读|COTTI｜流量冲击后排序总体变好，新类别为什么反而变差？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/KeepItSimple/精读|KeepItSimple｜生成式推荐训练加候选多选题值得吗？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FANCI/精读|FANCI｜共享运力时怎样检验局部收益有没有挤走其他订单？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/VarianceOptimalAB/精读|VarianceOptimalAB｜有限随机流量应该分给哪类动作差异？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ExecJudges/精读|ExecJudges｜低成本代理评判能否替代独立人工标签选择模型？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/BudgetedProperLoss/精读|BudgetedProperLoss｜强调决策阈值的损失能否稳定胜过普通预测损失？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SACES/精读|SACES｜短期应答能辅助选版本，但什么时候不能代替最终履约？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/NewsPopularity/精读|NewsPopularity｜生成召回去重后变多样，真的会更准确吗？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/KMUCB/精读|KMUCB｜效果成熟得慢时，探索上界应按样本数还是有效随访算？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/HierarchicalConformal/精读|HierarchicalConformal｜批量评估多个城市时，能否控制滚动选错的比例？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FeedbackDecoupling/精读|FeedbackDecoupling｜用户说接受，能不能作为任务真成功的训练标签？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DFRL/精读|DFRL｜训练决策损失时，怎样用少量精确求解防止优化目标走偏？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CalibratedReadout/精读|CalibratedReadout｜模型或裁判反馈用于晋级前，怎样验证概率分数仍可信？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/GainReason/精读|GainReason｜生成式推荐的解释句，哪些真的改善下一项预测？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/VerRec/精读|VerRec｜只有一个结果分时，为什么不同错误会得到同一个反馈？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SensorWM/精读|SensorWM｜怎样把观察历史与可以采取的动作分开预测？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/LeDAS/精读|LeDAS｜样本该按当前损失选，还是看它学得快、忘得快？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RTC-DR/精读|RTC-DR｜服务时少一个字段，怎么用日志估值降级后的策略？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaptiveSurrogateTrial/精读|AdaptiveSurrogateTrial｜长期结果还未成熟，怎样设计用短期信号更新的实验？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SurrogateMeasurementDesign/精读|SurrogateMeasurementDesign｜短期试验该采哪些字段，才能与长期历史数据接起来？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/LongTailAugment/精读|LongTailAugment｜给长尾合成训练交互，会不会与总指标冲突？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SafeDriftSelection/精读|SafeDriftSelection｜补新场景训练样本时，能否约束旧场景退化的幅度？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DiscoverHTE-DoseCurves/精读|DiscoverHTE-DoseCurves｜不同人群对补贴档位的响应形状是否真的一致？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/WeightedPFN/精读|WeightedPFN｜当训练样本的出现由选择机制决定，PFN 怎样使用给定权重？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MultiArmITEIntervals/精读|MultiArmITEIntervals｜连续结果的多档处理预测，什么时候需要不相连的预测集合？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TreatmentEffectsExtreme/精读|TreatmentEffectsExtreme｜策略对极端等待或成本的影响，是否与均值方向不同？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DAiSy/精读|DAiSy｜用常规训练反传得到的反馈，能否实时选更值得训练的样本？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AgentExperienceSelection/精读|AgentExperienceSelection｜样本打分重要，还是先固定各任务和动作的覆盖更重要？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MCPaced/精读|MCPaced｜用便宜代理选训练样本时，怎样把成熟标签留给真正不确定的选择？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ELBO-TDS/精读|ELBO-TDS｜促销或供需拐点附近，时间外排序是否能靠扰动一致性变稳？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MissingExposureAIPW/精读|MissingExposureAIPW｜真实展现或干预记录缺失时，双重稳健的估计还会偏多少？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TimeToSplit/精读|TimeToSplit｜抽取序列末项当标签，会不会把真实时间外的选模排序排错？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DistributionalAuditATE/精读|DistributionalAuditATE｜少量真实结果复核，怎样估计两种策略的整个结果分布？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ClassFlippingRCT/精读|ClassFlippingRCT｜稀有正例的随机实验里，怎样重分配训练标签又保留效果定义？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DriftOrImmaturity/精读|DriftOrImmaturity｜新一批完单率下降，怎样检验只是标签没成熟还是真漂移？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PACEFeatureScreening/精读|PACEFeatureScreening｜特征初筛能否用预训练列表示识别原始相关性看不到的信号？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TrustMatters/精读|交错信用校正能控制信任偏置下的误报，但是否仍会选出与独立A/B目标不同的排名器？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SharpRegret/精读|同样的低秩表示重构误差，为何在近确定标签时产生不同阶的概率损失？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/GradientAudit/精读|只剩最终模型时，梯度分配能否比损失或特征分数更可靠地找出记录错误标签？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MLLabelFTL/精读|在真实/机器标签同分布且标签器独立时，历史调权能否带来同计算预算的收敛改善？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PACT/精读|受限教师与冻结表示原型能否在等成本下防止适配时记忆噪声标签？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/opd-teacher-proximity/精读|选择蒸馏教师时，最强解题者是否一定最会教当前学生？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/fork-preference-distillation/精读|教师偏好的下一步很少被学生采到，如何提供可学习且不盲目硬标签化的信号？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/sampler-drift-learning-error/精读|模型反复学习自己的并行生成文本后退化，错在生成数据还是训练未复原数据？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/fedbare-server-recalibration/精读|服务器只有少量已知类标签、客户端完全无标签且混有未知类时，怎样降低高置信错误伪标签，并给检测头补充未被标注负例覆盖的方向？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/fedso-crossfit-label-trust/精读|客户端的错标方向不同，单一全局置信度容易误伤难例；怎样在没有干净训练标签时，为每条原标签获得独立第二意见，并避免学生记忆自己的错误后再自我确认？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/VQAGD/待核验|Counterfactual Reasoning for Robust Visual Question Answering｜证据待核]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/OODKD/待核验|OOD Generalization using Confidence Aware Multi-Teacher Knowledge Distillation｜证据待核]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ADD/精读|学生是否能靠减少某候选区域的概率质量来降低蒸馏损失，而没有真正修正区域内的候选相对排序？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AETDICE/精读|多目标均衡究竟应在每次服务过程内满足，还是仅在许多过程的平均结果上满足？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CPJDOT/精读|少量目标域标签下，能否让模型学习更适合输出紧凑预测集合的分数，而不只追求top-1准确率？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ConTra/精读|检索向量里的文档上下文无法被重排器读取时，能否以可复用文本前缀传递信息并控制幻觉和成本？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ElasticCoding/精读|噪声标签使类内压缩与全局表示扩张冲突时，能否用训练信号减轻压缩而保留表示？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FewAnomalyLabels/精读|少量已确认异常应拿来挑现成检测器，还是训练一个分类器？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/HydroSAM/精读|固定预测结构下，SAM的跨时间改善是否与平坦性相关，哪些常用sharpness代理会失效？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/KuaFuCredit/精读|长序列增量记忆的奖励变化，究竟来自本轮修改还是评估输入变化与旧状态？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MixtureThenSelect/精读|同样的样本价值分数下，先定任务配比再选域内样本，是否比全局排序或均匀配比更有效？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PersonalizedQuerySuggestion/精读|每条建议变好是否足以改善整组建议，集合收益又有多少只是多生成几条？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PreferenceSortingLoss/精读|从少量有序判断学习单调价值函数时，应拟合类别中心还是只惩罚越过类别边界？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SeqSC/精读|训练策略与采样器不一致时，为什么token分数居中叠上整序列权重仍会漂移？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TokenLevelNameBias/精读|同一文本仅替换姓名后检索分数变化，能否定位到具体查询token并辨别身份特异性？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CVCI/精读|大量可能混杂的观察数据，应以多大权重参与估计实验总体的平均处理效应？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PrimalDualPreference/精读|只掌握分开的收益与成本偏好时，如何训练可控约束策略，并知道偏好误差与覆盖不足怎样传到约束违背？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CrossEntropyGap/精读|长尾类别训练慢是否来自类别频率对梯度幅度的双重缩放，符号归一化是否在等预算下缓解尾部欠拟合？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TwoLayerCNNAlignment/精读|训练前期损失不动时，表示方向是否已在学习，且这种阶段性来自小初始化还是权重共享？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/BatchMax/精读|有限列选择预算下，增加少量候选评分能否降低最终重建误差，并覆盖额外计算成本？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ApaKD选择性获取与保留/精读|教师更强但会错时，如何避免蒸馏覆盖学生原本正确知识？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SSA学生决策保护/精读|在策略蒸馏怎样保留学生自己的有效解法？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaOPD按来源修正prefix replay/精读|固定教师交互回放池上进行多轮蒸馏，如何减少学生不可达历史和教师不适配续写的影响？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ParityReplay筛后日志偏差修复/精读|自训练日志删掉全对/全错组后，如何估计未过滤rollout的统计？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TROD可逆变换方向自蒸馏/精读|没有额外标签时能否放大模型已有但弱的顺序敏感性？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/生成式数据清理蒸馏级联/精读|如何保留更多有用预训练数据且使人工规范可低成本执行？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PrefixOPDAudit/精读|专家更强是否学生就更强，怎样以最少教师查询转移能力同时保留其他路线？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/OSPO-群体优势与单步派单训练/精读|OSPO：共享群体优势何时能省掉派单 critic]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/LLM-DD-语义与正交标签混合的数据蒸馏/精读|小样本代表集能否利用类别语义，但避免语义近邻把不同标签压得过近]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/GSODDS/待核验|用梯度子空间与集合覆盖选样是否真正改善等总成本微调，且公开目标是否满足声称的单调子模保证？｜证据待核]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RefineThenCalibrate/精读|最优原始logloss的训练轮次是否也是校准后最优？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/Bootleg/精读|序列自监督预训练的教师目标是否过于单一且随训练漂移？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TabRSI/精读|合成样本没有自然成对关系时怎样用质量反馈？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SemiPrune/精读|预训练表示不适配目标域时，数据剪枝怎样避免只按错误置信度选样？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CIndexIllusion/精读|高C-index的履约时间模型是否足以支持概率阈值和策略决策？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TieHandlingAudit/精读|量化分数或规则分数的NDCG提升是否来自正例默认排在最前？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RetrievalGroundedCredit/精读|稀疏终局奖励之外的辅助反馈，应当回传给哪些中间步骤？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AdaOPD/精读|教师强但与学生输出分布不一致时，蒸馏为何崩溃、怎样决定何时减少模仿？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FeedbackBudgetTTA/精读|模型持续更新中，增加反馈量和提高反馈质量哪个有用，怎样避免评价被更新数据污染？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ReferenceCalibratedUnlearning/精读|训练目标可以持续下降时，怎样识别纠正过度并选择合适checkpoint？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MIB-Fair/精读|某些分群几乎没有正例，如何估计和约束误差率？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DUL/精读|怎样让独立预训练的辅助表示补充成熟排序器，而不把表示训成只能服务一个模型的补丁？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MedScope/精读|结构化输出的遗漏能否用局部监督有效修复？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MarketingSynth/精读|合成反馈像真实人群，是否就能支持动作对比？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/HAFAR/精读|LLM生成画像或伪样本是否把不可靠偏好放大到推荐训练？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SuGA/精读|多任务收益不足，是采样比例不合适，还是共享模块梯度互相冲突？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CURE/精读|真实监督如何约束伪监督更新，联合归一化是否真的增加独立机制？｜证据待核]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CanonicalTargeting/精读|均值上无偏，为什么平均log-odds仍可能一阶有偏？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DSKD/精读|一个token的多个原型，怎样避免把不相关语义都压给学生？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MultiTeacherPretraining/精读|领域数据有限时，跨模态教师是否比从头重建预训练更有效？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TreeKD/精读|传统模型中的规则知识能否帮助通用模型，而不让它盲从错误规则？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RubricEmbeddings/精读|仅删除敏感字段，为什么富表示仍可能继承历史标签偏差？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PretrainingAcceptanceGate/精读|复杂模型开训前，哪些廉价对照能揭示评估数据的问题？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TRACE/精读|跨人群漂移时，源模型何时该复用，何时必须本地适配？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CrispyDrug/精读|两类动作没有同一输入空间，能否按结果语义对齐？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/IRISOPD/精读|多专家蒸馏的收益来自更好的教师，还是来自学生当前状态上的监督？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PUTreatment/精读|只有部分处理被标记时，能否把未标记当对照？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ActionContrastDPO/精读|单一置信度阈值无法选择多个动作时，怎样构造有效训练对？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/NetworkLocalizedDR/精读|共享资源造成个体间影响时，独立样本DR还能否成立？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AssessThenAnswer/精读|教师既要约束错误又要保留可用行为时，怎样避免一味拒绝？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MATE/精读|CATE排序指标接近随机，是否就能判定增量模型无效？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RIDE/精读|昂贵推理能否只用于训练，线上仍保持一次前向？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PairFlow/精读|缩小训练集时，只保留输入分布是否会丢失输入与标签关系？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/VISTA/精读|多教师蒸馏能否省调用，同时保持完整教师池的更新方向？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/IdentitySwapAudit/精读|去重、采样与模型选优的收益，如何避免被评估污染误导？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CFPIdentification/精读|未知干预靶点时，多少实验环境足以识别潜在因果结构？]]

- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ReActOPSD/精读|学生走错轨迹后，怎样利用离线提示而不让部署策略依赖提示？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ModalityWeightAudit/精读|打乱门控会退化，是否足以证明个性化门控有价值？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/LayerwiseReplayGeneralization/精读|增量训练遗忘来自回放样本不足还是表征更新后的失配？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FocalSwap/精读|最近一次行为和整段历史究竟提供了多少不可替代的排序信息？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MajorityPseudoLabelAudit/精读|自训练多数伪标签怎样控制不可靠监督？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FLIC/精读|选特征时怎样控制头部任务与稀有任务的取舍？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TRSD/精读|蒸馏增量学习怎样兼顾新任务和旧能力？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CausalDeduplicatedOPD/精读|较大蒸馏 loss 是多个独立错误，还是上游一次错误的重复后果？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ReciprocalLabelDiffusion/精读|可疑标签能否通过预测与去噪互相指导改善？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FixedQueryIndexAudit/精读|低成本查询侧适配的收益能否超过公平校准基线，并在真实候选规模下成立？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PATTokenizer/精读|长尾候选被生成式召回漏掉，是下游排序问题还是 tokenizer 已把交互压在少量token上？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PLOOSurvivalAdjustment/精读|特征较多的小样本实验中，回归降方差是否反而制造显著性？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ECOS/精读|加强教师信号时如何避免学生过早丢失探索？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FedMADS/精读|筛选新增标签时，能否同时发现表示层与预测层尚未协调的样本？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CrossDomainAttribution/精读|跨域序列模块的收益来自新增信息，还是参数、身份通道和目标域骨干变化？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/OnPolicyInfluence/精读|自采样训练中，哪些事件真正影响最终模型？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/BSTEPP/精读|滑窗看异质效果时，如何避免重复计数和重叠导致的先验放大？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MahalanobisMarginAudit/精读|更长训练能否补偿表示中任务不可分，怎样在训练前判断？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/StructuralBiasGauge/精读|旧任务混淆来自遗忘，还是独立 softmax 头之间的偏置与尺度不可比？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TemporalPseudoLabelAudit/精读|单步预测准确率变好，为什么完整序列任务仍然失败？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MOSAIC/精读|缺失率不同的字段怎样公平比较选择价值？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/GlobalAnchoredLearning/精读|无法回放历史数据时怎样减少增量遗忘？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/APTE/精读|怎样利用廉价评委扩充评价，同时避免机器偏好偏离真实目标？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ActivationNormalizationPlasticity/精读|增量模型难以继续学习时，是否存在基础训练配置问题？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TAIL/精读|怎样用低筛选成本选出对当前模型有帮助的数据？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TeacherReachability/精读|学生能否吸收更强教师，如何辨别容量与训练问题？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CATE-MNAR/精读|缺失值会怎样改变可识别的因果目标？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DC-PML/精读|多标签伪标注中，竞争式归一化是否压低真实标签监督？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/PPAT/精读|少量真标签怎样可靠估计模型风险，而不把伪标签当真值？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ConstraintAwareSyntheticTabular/精读|统计相似的合成样本是否违反字段关系，如何区分发现与修复收益？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FW-Swap/精读|极小标注预算下，分布覆盖是否优于随机或原型选点？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/MINT/精读|多步回报能否适应策略偏离而避免长回传方差？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SelfConsistentLookaheadMarginals/精读|主动选样的高信息分，是否只是近似重训与旧模型不一致？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ScarceLabelsEqualCompute/精读|缩减标签或样本时，预训练收益究竟来自数据覆盖、监督信号还是额外计算？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/REAL/精读|自动标注怎样改进标签质量，同时避免解释与规则自己强化错误？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/TwoTowerPopularityGeometry/精读|抽样频次怎样与双塔向量范数、召回打分共同产生热门偏置？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/EndogenousContexts/精读|选样或策略反馈如何改变因果结构与评估有效性？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/RobustTabularPrior/精读|更多上下文会学到更多信号，还是更忠实地学到记录错误？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/DRQuantileUnmeasuredConfounding/精读|不可观测混杂下，什么额外代理/工具变量条件允许估计效果分布？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/FalOTS/精读|标签移位时，锐度优化能否用目标先验纠正优化方向？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CausalGroupDecomposition/精读|跨场景指标变化可以解释成哪类因果效应，哪些只能做描述分解？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/Cox-OPD/精读|教师在偏离轨迹上的后续监督是否仍同等有用？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/EarlyGainsCheckpointRisk/精读|用短训练代理选模型或优化器，是否会错选并低估尾部损失？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/ReHedge/精读|主动查询收益来自选样还是分类器与回放？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/CounterfactualResponseIdentifiability/精读|所谓世界模型改进是在学习真实响应，还是修补错误预处理？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/SampleFrequencies/精读|自训练候选能否把多次采样的一致性直接当概率？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/AvailabilityBias/精读|把当时已不可用的好候选当负例，会怎样扭曲模型训练与离线选模？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/OPDRecoveryTransferForgetting/精读|专家蒸馏所得提升来自数据域还是教师能力，扩大训练是否影响未训练能力？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/LabelNoiseMatrixSensing/精读|训练误差已到零后，噪声为何仍可能改变泛化？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/EarlyOfflineConversionEvaluation/精读|标签未成熟时，离线评估会不会系统性淘汰更好的履约/转化模型？]]
- [[研究前沿/训练目标与数据反馈/01-论文原文与精读/IncrementalStochasticTreatmentEffects/精读|策略相对效应的估计目标随倾向模型变化时，怎样避免把目标变化当估计改善？｜证据待核]]

<!-- 自动索引结束 -->

<!-- 全库方法索引开始 -->
[[研究前沿/训练目标与数据反馈/存量论文分层索引|按主读、储备与待核验找资料]]

- [[模型迭代思想记录/LCM-Promo：怎样把带场景的历史行为用到预测里|LCM-Promo：怎样把带场景的历史行为用到预测里？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/ValidatableUplift/精读|Interpretable and Validatable Uplift Modeling]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/UpliftBench/精读|UpliftBench: Revealing Outcome-Regime and Objective Mismatch in Uplift Evaluation]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PPDF/精读|PPDF：Prediction-Powered Data Fusion for Treatment Effect Estimation]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/CMTP/精读|Heterogeneous Effects of Continuous Treatments via Conditional Modified Treatment Policies]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/SIRNET/精读|SIRNET: Causal Adaptation of Pretrained Embeddings for Semiparametric Treatment-Effect Estimation Under Surrogacy]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/DoubleDiagonal/精读|The Double Diagonal Estimator: Reducing Bias in Two-Sided Marketplace Experiments]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/MultiLTMLE/精读|Doubly-robust causal inference for multi-valued treatment regimes with recurrent neural networks]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/ValidatedDigitalTwins/精读|Experimentally Validated Digital Twins: Evaluating Workforce Training Programs in the Age of Big Data]]
- [[模型迭代思想记录/多档干预下，怎样判断对一个人再加一档是否值得|多档干预下，怎样判断对一个人再加一档是否值得？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/NEDNet/精读|Network Effect Decomposition for Causal Effect Estimation under Network Interference]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/MultiOutcomeAggregation/精读|Aggregating treatment effects across multiple outcomes]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/NetworkDesignRisk/精读|干扰网络中的联合曝光与设计风险]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/OnsagerOPE/精读|同样本奖励模型的早停与策略价值校正]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PFNNuisance/精读|Does Predictive Performance Translate to Causal Performance? Evaluating tabular foundation models as nuisance learners for causal effect estimation]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/SCOUTOutcome/精读|Causal Outcome Learning with Noisy Proxies]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PolicyExposure/精读|邻居也受干预时该估哪一种增量]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PolicyRisk/精读|策略改变样本分布后怎样限制下一轮超风险概率]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/MultiLoggerIPS/精读|多套日志策略该如何合并才有较小估值方差]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/LoggerAcquisition/精读|有限预算下应从哪套历史政策追加一条观测]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/JubileeOPE/精读|多种离线估值一致时，怎样发现它们共同偏了]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/JointHTECalibration/精读|Non-normal Limits and Joint Calibration of Cross-fitted Heterogeneity Tests]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PlatformRandomizationSide/精读|One-Sided Randomization in Two-Sided Platform Experiments: Which Side Should be Randomized?]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/StrategicEligibility/精读|Strategic Causal Policy Learning with Manipulable Eligibility]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/CoarsenedCovariates/精读|Lost in the Bins: Treatment Effects with Discretized Covariates]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.18411/精读|样本人群的增幅能用来排全站收益吗？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.18444/精读|同组成员会相互影响时，怎样找到达到目标的最低干预比例？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.18128/精读|重尾结果下，改回归损失与截断增广残差有什么区别？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2608.05434/精读|多档连续决策能否兼顾结果分位数与风险约束？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.18945/精读|一项活动对后续参与的增量，能否拆成直接影响与多个中介路径？]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/arXiv-2611.17463/精读|迟到的履约结果，怎样用于下一次预测又不泄漏未来？]]
- [[模型迭代研究知识库/60_压缩与系统/RecoGEM_短码与宽束搜索的线上服务|每步解码的候选数不同，推理引擎能省多少时间？]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/RCIF/精读|RCIF：Reduced Cost Influence Functions for Predict-then-Optimize under Noisy Data]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/ProjectedIV/精读|Estimating Average Treatment Effects with Projected Instrumental Variables]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/SelectiveTrees/精读|Selective inference for pruned interaction trees with known unequal variances in randomized trials]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/IMMD-Flow/精读|Sampling Interventional Distributions with Orthogonal MMD Flow]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PotentialEffectsInterval/精读|Estimating Treatment Effects with a Single Arm Clinical Trial and Data Summaries from an External Control Group: is it Possible?]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/JointPOBounds/精读|Identification and Bounding of Joint Expectation over Potential Outcomes]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/CaseOnlySCCS/精读|Causal Inference from Self-controlled Case Series]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/HeterogeneousIV/精读|Heterogeneous treatment effect estimation with instrumental variable methods]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/SubgroupMaxT/精读|重叠人群的最大统计量校正]]
- [[研究前沿/面向决策的履约建模/01-论文原文与精读/BacktrackingOT/精读|用独立噪声约束审计反事实情景]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/ProximalDiD/精读|Proximal Difference-in-Differences for Causal Learning under Confounding and Outcome Drift]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/ExcursionTD/精读|显式控制目标策略连续执行多少步]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/GraphBanditPrune/精读|部分因果图能排除哪些不值得探索的动作]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/EffectBlockTest/精读|控制其他变量后特征组还能解释多少增量异质性]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PanelFA/精读|Semiparametric Inference in Panel Data with Interactive and High-dimensional Confounding]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/MultiClusterIV/精读|Instrumental variables with treatment clusters]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/RMPW/精读|Ratio-of-mediator-probability weighting for causal mediation analysis: estimation, extensions, and practical guidance]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/HELPIV/精读|Hedging out the HEDGE Bias: Identifying Dynamic Partial-Equilibrium Effects with Panel LP-IV]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/HiFIVE/精读|Causal Learning with Invalid Instruments for High-dimensional Imaging Responses]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/CausalUCB/精读|Online Causal Configuration for Networked Systems via Doubly Robust Steady-State Learning]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/CausalDef/精读|Constraints on Causal Inference as Experiment Comparison: A Framework for Identification, Transportability, and Policy Learning]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/KernelCF/精读|When Covariance Is Not Enough: Kernel-Based Regularization for Single-Cell Counterfactuals]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/ExternalValidityBounds/精读|A Sensitivity Framework for Assessing External Validity]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PretrendSpillover/精读|Doubly robust estimation of direct and spillover effects using multiple pre-treatment periods]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/CompleteCaseTransport/精读|When Listwise Deletion Works: Causal Diagrams and Complete-Case Regression]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/WeakIVCrossfit/精读|Weak-Instrument Inference and Model Diagnostics in Double Machine Learning for Linear Instrumental Variable Models]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PosteriorAttributionBounds/精读|Sharp bounds for posterior causal attribution given complete factual records]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/SpatialConfoundingBounds/精读|Identifiability and partial identification under spatial confounding in additive risk models]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/PostRelaxationProjection/精读|Inference After Model Refutation: Uniform Post-Relaxation Inference for Partially Identified Models]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/InverseConfoundingApplications/精读|Inverse Confounding Analysis: Part 2. Applications to Real- World Observational Data]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/FedTrialATE/精读|不同试验的分流比例不同，怎样合并出目标人群的平均增量？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/GraphSCM/精读|没有上线前记录的地区，可以借相邻地区估计增量吗？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.18116/精读|分期干预估计的所有权重都为正，置信区间就可靠吗？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.17875/精读|历史对照在哪一步加入，才能改善新实验的分配效率？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.19209/精读|只有少数单元受处理时，怎样给单个时点的反事实加区间？]]
- [[研究前沿/uplift模型迭代/01-论文原文与精读/arXiv-2611.18291/精读|双向反馈会同时破坏两个方向的工具变量分析吗？]]
- [[论文精读/自动出价论文精读/02_AIGB：怎样生成完整出价轨迹|AIGB：怎样生成完整出价轨迹]]
- [[论文精读/自动出价论文精读/03_GAVE：怎样超过历史次优轨迹|GAVE：怎样超过历史次优轨迹？]]
- [[论文精读/自动出价论文精读/04_GRM：怎样显式、可靠地满足预算与 CPA 约束？|GRM：怎样显式、可靠地满足预算与 CPA 约束？]]
- [[论文精读/自动出价论文精读/05_LBM：怎样将LLM推理能力引入自动出价|LBM：怎样将 LLM 推理能力引入自动出价？]]
- [[论文精读/自动出价论文精读/06_AuctionNet：自动出价仿真与大规模竞价基准|AuctionNet：自动出价仿真与大规模竞价基准]]
- [[论文精读/自动出价论文精读/07_GAS：生成式自动出价的后训练搜索|GAS：使用后训练搜索的生成式自动出价]]
- [[论文精读/自动出价论文精读/08_Guide：统一建模与探索的生成式自动出价|Guide：统一建模与探索的生成式自动出价]]
- [[论文精读/自动出价论文精读/09_GRAD：生成式预训练与多专家动作探索|GRAD：生成式预训练与多专家动作探索]]
- [[论文精读/自动出价论文精读/10_DRIVE：分布式动作、检索增强与价值评估|DRIVE：Distributional and Retrieval-Augmented Bidding with Value Evaluation]]
- [[论文精读/自动出价论文精读/11_PRIME-PPO：约束公平与网约车动态定价|PRIME-PPO：约束公平与网约车动态定价]]
- [[论文精读/自动出价论文精读/D3-Subsidy：城市级司机补贴的序贯控制|D3-Subsidy：城市级司机补贴的序贯控制]]
- [[论文精读/自动出价论文精读/出价因果决策论文精读/01_DFCL：怎样让因果预测直接服务营销资源分配|01_DFCL：怎样让因果预测直接服务营销资源分配]]
- [[论文精读/自动出价论文精读/出价因果决策论文精读/02_Bi-DFCL：怎样用RCT与OBS共同优化营销决策|02_Bi-DFCL：怎样用RCT与OBS共同优化营销决策]]
- [[2026推荐系统论文地图/论文/P7_探索多目标与增量价值/DREAM_2608_09408|DREAM · 会话意图能否指导现有推荐策略的配额与权重]]
- [[2026推荐系统论文地图/论文/P7_探索多目标与增量价值/DragonBandit_2608_10182|DragonBandit · 固定营销预算下应把机会分给哪些用户]]
- [[2026推荐系统论文地图/论文/P7_探索多目标与增量价值/PRL-PUTS_2605_16344|PRL-PUTS · 每个用户是否真的需要不同的多目标权重]]
- [[2026推荐系统论文地图/论文/P7_探索多目标与增量价值/PinEqualizer_2607_22518|PinEqualizer · 新内容最早在哪一层失去曝光机会]]
- [[2026推荐系统论文地图/论文/P7_探索多目标与增量价值/Soft_Curriculum_2609_35783|Soft Curriculum · 周期性训练权重比长期静态补偿多带来什么]]
- [[2026推荐系统论文地图/论文/P7_探索多目标与增量价值/URED_2611_05997|URED · 高分但从未曝光的物品能否重新获得机会]]
- [[2026推荐系统论文地图/论文/P7_探索多目标与增量价值/Uncertainty_Calibration_2605_17788|Uncertainty Calibration · 低活跃与高活跃用户该如何使用预测不确定性]]
- [[因果营销论文地图/论文/AdPOM_组合素材|博报堂 Ad-POM：先决定素材组合结构，再选择具体素材]]
- [[因果营销论文地图/论文/BUOPLR|BUOPLR：联合决定什么时候、用什么样式触达，收益来自哪里]]
- [[因果营销论文地图/论文/CHAUN_RA-IPS|CHAUN + RA-IPS：把处理/对照的信息共享与隐藏混杂稳健性拆成两个模块]]
- [[因果营销论文地图/论文/CanniUplift|CanniUplift：把商家局部增量对齐到平台净增量]]
- [[因果营销论文地图/论文/Causal_Action_Geometry|Causal Action Geometry：需求水平会漂移，动作之间的相对优劣能否保留]]
- [[因果营销论文地图/论文/ETDC_HCA|ETDC+HCA：先纠正“谁抢到了归因”，再谈营销预算]]
- [[因果营销论文地图/论文/Flywheel|腾讯 Flywheel：分享功能的价值不能只看被随机到实验组的人]]
- [[因果营销论文地图/论文/FunnelCausalNet_漏斗与收入|FunnelCausalNet：从“转化×客单”到多档券净收入分配]]
- [[因果营销论文地图/论文/Google_Meridian_GeoX|Google Meridian GeoX：同时审计区域实验的设计效率与假阳性]]
- [[因果营销论文地图/论文/Google_VALOR_收入uplift|Google VALOR：把销售人员分配给真正值得劝服的客户]]
- [[因果营销论文地图/论文/Lyft_NBA|Lyft NBA：因果转移模型 + 约束 MDP，让发券投资到长期状态变化]]
- [[因果营销论文地图/论文/Meituan_阶梯激励预算|美团：按请求生成阶梯激励，复用轨迹分布与预算分配]]
- [[因果营销论文地图/论文/Netflix_Blending_代理与北极星|Netflix Blending：根据实验精度，决定代理指标和北极星各占多少权重]]
- [[因果营销论文地图/论文/Offline_MBRL|字节 Offline-MBRL：激励广告需要同时学“来不来、完不完、值多少钱、下次如何”]]
- [[因果营销论文地图/论文/Pinterest_商业召回因果门控|Pinterest：商业召回应在什么时候触发]]
- [[因果营销论文地图/论文/ReAlloc|ReAlloc：固定预算下，学“钱从哪挪到哪”而非只学响应值]]
- [[因果营销论文地图/论文/Spotify_双阈值增量推荐|Spotify：标签窗口不一致时，先做双阈值触达，不把两个概率硬减成uplift]]
- [[因果营销论文地图/论文/Tatari_CEM_DML|Tatari：先修正控制人群与时间窗，再用 CEM + DML 估计广告增量]]
- [[因果营销论文地图/论文/Teads_分层贝叶斯|Teads：用分层 Poisson 模型汇总稀疏 CPA 实验，再用业务门槛做发布决策]]
- [[因果营销论文地图/论文/长期效果业界共识|长期效果业界共识：用短期实验做更好的长期决策]]
- [[因果营销论文地图/补充/Amazon_销售损失因果诊断|Amazon：先诊断销售为何下滑，再决定改价、补货或投广告]]
- [[因果营销论文地图/补充/CASH_广告主补贴|快手 CASH：只让有证据支持的预测进入广告主补贴分配]]
- [[因果营销论文地图/补充/DCEO_长期代理排序|DCEO：用用户级目标学习搜索排序代理，因果量仍需独立校准]]
- [[因果营销论文地图/补充/GOAL_邻近决策|快手 GOAL：历史条件生成激励，并控制全局 ROI]]
- [[因果营销论文地图/补充/GrowthGR_长期商品增长|GrowthGR：把新品增长分数接入生成式召回，点击因果识别仍需补证]]
- [[因果营销论文地图/补充/GrowthLoop_跨渠道归因错配|GrowthLoop：需求在A平台产生，成交却被B平台记功]]
- [[因果营销论文地图/补充/Microsoft_广告回报_历史再发表|Microsoft合作研究：品牌广告究竟增加了多少访问]]
- [[模型迭代研究知识库/10_训练动力学/T01_先学内容再开放历史信号_RC|T01｜先学内容，再开放历史信号：Representation Curriculum]]
- [[模型迭代研究知识库/10_训练动力学/T04_梯度方向与幅度分离_CAMEGrad|T04｜冲突方向与更新幅度分开验证：CAME-Grad]]
- [[模型迭代研究知识库/20_数据监督/D01_FROST_真实梯度锚定过滤|D01 FROST：用真实训练梯度判断合成监督何时有用]]
- [[模型迭代研究知识库/20_数据监督/D02_TATC_条件样本价值|D02 TATC：先问标签更新是否正确，再问它补哪块信息]]
- [[模型迭代研究知识库/20_数据监督/D03_负例有效性与采样分离|D03 Evidence Before Sampling：先证明可当负例，再决定抽谁]]
- [[模型迭代研究知识库/20_数据监督/D04_BOAR_多行为缺失与噪声分治|D04 BOAR：辅助行为缺失与辅助行为不可靠，需要相反操作]]
- [[模型迭代研究知识库/20_数据监督/D05_BestOfN_标签生成改变目标|D05 Best-of-N：更好的正例为何不一定造出更好的训练集]]
- [[模型迭代研究知识库/30_诊断泛化/G01_CRL_观察日志到线上泛化|G01｜CRL：离线持平为什么仍可能带来线上收益]]
- [[模型迭代研究知识库/30_诊断泛化/G02_TGH_序列推荐捷径审计|G02｜TGH：先证明评测真的需要你新增的模型能力]]
- [[模型迭代研究知识库/40_决策导向/O02_JacobianRank_决策损失为何无效|Jacobian Rank Collapse：换了业务loss，为什么还是没学到新东西]]
- [[知识体系/04-因果推断/专题/03_CFR与DR-CFR：原理、对比与落地|CFR 与 DR-CFR：原理、对比与落地]]
- [[因果营销论文地图/待核实/M-DLRI_候选|M-DLRI 如何估计多种补贴叠加后的增量]]
- [[因果营销论文地图/待核实/STEAL_证据待补|STEAL 怎样用短期实验估计推荐策略的长期效果]]
<!-- 全库方法索引结束 -->
