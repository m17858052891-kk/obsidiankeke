# 训练目标与数据反馈 · 可复用方法卡

<!-- 自动索引开始 -->
### 最小采用单元与证据

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SHIP-核心机制与验证|SHIP｜单候选校准通过，筛选后真正放出的结果还可靠吗？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CARE-ReSee-核心机制与验证|CARE-ReSee｜再获取一次信息的收益，能否直接监督到继续决策上？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/COTTI-核心机制与验证|COTTI｜流量冲击后排序总体变好，新类别为什么反而变差？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CanniUplift-核心机制与验证|CanniUplift｜局部产品收益、全平台增量与实际支付如何分开？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FunnelCausalNet-核心机制与验证|FunnelCausalNet｜漏斗约束能不能把完单增量和成本／价值估计分清？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FANCI-核心机制与验证|FANCI｜共享运力时怎样检验局部收益有没有挤走其他订单？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SACES-核心机制与验证|SACES｜短期应答能辅助选版本，但什么时候不能代替最终履约？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DFRL-核心机制与验证|DFRL｜训练决策损失时，怎样用少量精确求解防止优化目标走偏？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/LeDAS-核心机制与验证|LeDAS｜样本该按当前损失选，还是看它学得快、忘得快？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/RTC-DR-核心机制与验证|RTC-DR｜服务时少一个字段，怎么用日志估值降级后的策略？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/AdaptiveSurrogateTrial-核心机制与验证|AdaptiveSurrogateTrial｜长期结果还未成熟，怎样设计用短期信号更新的实验？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DiscoverHTE-DoseCurves-核心机制与验证|DiscoverHTE-DoseCurves｜不同人群对补贴档位的响应形状是否真的一致？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DAiSy-核心机制与验证|DAiSy｜用常规训练反传得到的反馈，能否实时选更值得训练的样本？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MCPaced-核心机制与验证|MCPaced｜用便宜代理选训练样本时，怎样把成熟标签留给真正不确定的选择？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ELBO-TDS-核心机制与验证|ELBO-TDS｜促销或供需拐点附近，时间外排序是否能靠扰动一致性变稳？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MissingExposureAIPW-核心机制与验证|MissingExposureAIPW｜真实展现或干预记录缺失时，双重稳健的估计还会偏多少？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TimeToSplit-核心机制与验证|TimeToSplit｜抽取序列末项当标签，会不会把真实时间外的选模排序排错？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DistributionalAuditATE-核心机制与验证|DistributionalAuditATE｜少量真实结果复核，怎样估计两种策略的整个结果分布？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ClassFlippingRCT-核心机制与验证|ClassFlippingRCT｜稀有正例的随机实验里，怎样重分配训练标签又保留效果定义？]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DriftOrImmaturity-核心机制与验证|DriftOrImmaturity｜新一批完单率下降，怎样检验只是标签没成熟还是真漂移？]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TrustMatters-机制与接入|TrustMatters｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SharpRegret-机制与接入|SharpRegret｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/GradientAudit-机制与接入|GradientAudit｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MLLabelFTL-机制与接入|MLLabelFTL｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PACT-机制与接入|PACT｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/opd-teacher-proximity-机制与接入|opd-teacher-proximity｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/fork-preference-distillation-机制与接入|fork-preference-distillation｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/sampler-drift-learning-error-机制与接入|sampler-drift-learning-error｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/fedbare-server-recalibration-机制与接入|fedbare-server-recalibration｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/fedso-crossfit-label-trust-机制与接入|fedso-crossfit-label-trust｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ADD-机制与接入|ADD｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/AETDICE-机制与接入|AETDICE｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CPJDOT-机制与接入|CPJDOT｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ConTra-机制与接入|ConTra｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ElasticCoding-机制与接入|ElasticCoding｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FewAnomalyLabels-机制与接入|FewAnomalyLabels｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/HydroSAM-机制与接入|HydroSAM｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/KuaFuCredit-机制与接入|KuaFuCredit｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MixtureThenSelect-机制与接入|MixtureThenSelect｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PersonalizedQuerySuggestion-机制与接入|PersonalizedQuerySuggestion｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PreferenceSortingLoss-机制与接入|PreferenceSortingLoss｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SeqSC-机制与接入|SeqSC｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TokenLevelNameBias-机制与接入|TokenLevelNameBias｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CVCI-机制与接入|CVCI｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PrimalDualPreference-机制与接入|PrimalDualPreference｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CrossEntropyGap-机制与接入|CrossEntropyGap｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TwoLayerCNNAlignment-机制与接入|TwoLayerCNNAlignment｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/BatchMax-机制与接入|BatchMax｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ApaKD选择性获取与保留-机制与接入|ApaKD选择性获取与保留｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SSA学生决策保护-机制与接入|SSA学生决策保护｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/AdaOPD按来源修正prefix replay-机制与接入|AdaOPD按来源修正prefix replay｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ParityReplay筛后日志偏差修复-机制与接入|ParityReplay筛后日志偏差修复｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TROD可逆变换方向自蒸馏-机制与接入|TROD可逆变换方向自蒸馏｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/生成式数据清理蒸馏级联-机制与接入|生成式数据清理蒸馏级联｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PrefixOPDAudit-机制与接入|PrefixOPDAudit｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/OSPO-群体优势与单步派单训练-机制与接入|OSPO-群体优势与单步派单训练｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/LLM-DD-语义与正交标签混合的数据蒸馏-机制与接入|LLM-DD-语义与正交标签混合的数据蒸馏｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/RefineThenCalibrate-机制与接入|RefineThenCalibrate｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/Bootleg-机制与接入|Bootleg｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TabRSI-机制与接入|TabRSI｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SemiPrune-机制与接入|SemiPrune｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CIndexIllusion-机制与接入|CIndexIllusion｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TieHandlingAudit-机制与接入|TieHandlingAudit｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/RetrievalGroundedCredit-机制与接入|RetrievalGroundedCredit｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/AdaOPD-机制与接入|AdaOPD｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FeedbackBudgetTTA-机制与接入|FeedbackBudgetTTA｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ReferenceCalibratedUnlearning-机制与接入|ReferenceCalibratedUnlearning｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MIB-Fair-机制与接入|MIB-Fair｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DUL-机制与接入|DUL｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MedScope-机制与接入|MedScope｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MarketingSynth-机制与接入|MarketingSynth｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/HAFAR-机制与接入|HAFAR｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SuGA-机制与接入|SuGA｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CanonicalTargeting-机制与接入|CanonicalTargeting｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DSKD-机制与接入|DSKD｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MultiTeacherPretraining-机制与接入|MultiTeacherPretraining｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TreeKD-机制与接入|TreeKD｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/RubricEmbeddings-机制与接入|RubricEmbeddings｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PretrainingAcceptanceGate-机制与接入|PretrainingAcceptanceGate｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TRACE-机制与接入|TRACE｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CrispyDrug-机制与接入|CrispyDrug｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/IRISOPD-机制与接入|IRISOPD｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PUTreatment-机制与接入|PUTreatment｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ActionContrastDPO-机制与接入|ActionContrastDPO｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/NetworkLocalizedDR-机制与接入|NetworkLocalizedDR｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/AssessThenAnswer-机制与接入|AssessThenAnswer｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MATE-机制与接入|MATE｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/RIDE-机制与接入|RIDE｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PairFlow-机制与接入|PairFlow｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/VISTA-机制与接入|VISTA｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/IdentitySwapAudit-机制与接入|IdentitySwapAudit｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CFPIdentification-机制与接入|CFPIdentification｜机制、依赖与证据]]

- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ReActOPSD-机制与接入|ReActOPSD｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ModalityWeightAudit-机制与接入|ModalityWeightAudit｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/LayerwiseReplayGeneralization-机制与接入|LayerwiseReplayGeneralization｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FocalSwap-机制与接入|FocalSwap｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MajorityPseudoLabelAudit-机制与接入|MajorityPseudoLabelAudit｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FLIC-机制与接入|FLIC｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TRSD-机制与接入|TRSD｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CausalDeduplicatedOPD-机制与接入|CausalDeduplicatedOPD｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ReciprocalLabelDiffusion-机制与接入|ReciprocalLabelDiffusion｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FixedQueryIndexAudit-机制与接入|FixedQueryIndexAudit｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PATTokenizer-机制与接入|PATTokenizer｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PLOOSurvivalAdjustment-机制与接入|PLOOSurvivalAdjustment｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ECOS-机制与接入|ECOS｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FedMADS-机制与接入|FedMADS｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CrossDomainAttribution-机制与接入|CrossDomainAttribution｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/OnPolicyInfluence-机制与接入|OnPolicyInfluence｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/BSTEPP-机制与接入|BSTEPP｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MahalanobisMarginAudit-机制与接入|MahalanobisMarginAudit｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/StructuralBiasGauge-机制与接入|StructuralBiasGauge｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TemporalPseudoLabelAudit-机制与接入|TemporalPseudoLabelAudit｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MOSAIC-机制与接入|MOSAIC｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/GlobalAnchoredLearning-机制与接入|GlobalAnchoredLearning｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/APTE-机制与接入|APTE｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ActivationNormalizationPlasticity-机制与接入|ActivationNormalizationPlasticity｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TAIL-机制与接入|TAIL｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TeacherReachability-机制与接入|TeacherReachability｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CATE-MNAR-机制与接入|CATE-MNAR｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DC-PML-机制与接入|DC-PML｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/PPAT-机制与接入|PPAT｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ConstraintAwareSyntheticTabular-机制与接入|ConstraintAwareSyntheticTabular｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FW-Swap-机制与接入|FW-Swap｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/MINT-机制与接入|MINT｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SelfConsistentLookaheadMarginals-机制与接入|SelfConsistentLookaheadMarginals｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ScarceLabelsEqualCompute-机制与接入|ScarceLabelsEqualCompute｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/REAL-机制与接入|REAL｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/TwoTowerPopularityGeometry-机制与接入|TwoTowerPopularityGeometry｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/EndogenousContexts-机制与接入|EndogenousContexts｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/RobustTabularPrior-机制与接入|RobustTabularPrior｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/DRQuantileUnmeasuredConfounding-机制与接入|DRQuantileUnmeasuredConfounding｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/FalOTS-机制与接入|FalOTS｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CausalGroupDecomposition-机制与接入|CausalGroupDecomposition｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/Cox-OPD-机制与接入|Cox-OPD｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/EarlyGainsCheckpointRisk-机制与接入|EarlyGainsCheckpointRisk｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/ReHedge-机制与接入|ReHedge｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/CounterfactualResponseIdentifiability-机制与接入|CounterfactualResponseIdentifiability｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/SampleFrequencies-机制与接入|SampleFrequencies｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/AvailabilityBias-机制与接入|AvailabilityBias｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/OPDRecoveryTransferForgetting-机制与接入|OPDRecoveryTransferForgetting｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/LabelNoiseMatrixSensing-机制与接入|LabelNoiseMatrixSensing｜机制、依赖与证据]]
- [[研究前沿/训练目标与数据反馈/02-可复用方法卡/EarlyOfflineConversionEvaluation-机制与接入|EarlyOfflineConversionEvaluation｜机制、依赖与证据]]

<!-- 自动索引结束 -->

<!-- 全库方法索引开始 -->
[[研究前沿/训练目标与数据反馈/存量论文分层索引|按主读、储备与待核验找资料]]

- [[研究前沿/uplift模型迭代/02-可复用方法卡/ValidatableUplift-honest-hierarchy|独立评估上的效应—异质性交织检验]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/ValidatableUplift-trickle-down|保留预算继续向下的TrickleDown检验]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/UpliftBench-policy-metric|按部署规则选择指标和校准阈值]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/UpliftBench-metric-audit|同预测上的uplift指标实现与稳定性审计]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/PPDF-drfusion|DR-Fusion：保留RCT目标的OBS融合损失]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/PPDF-balance|目标相关矩平衡与校准噪声]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/CMTP-duplicate-nudge|复制数据的连续剂量局部效应学习]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/CMTP-direct-stabilization|直接CMTP的自然分布稳定化]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/SIRNET-shared-adapter|服务正交估计的共享辅助任务适配器]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/SIRNET-orthogonal-surrogate|处理后代理的臂内边际化与缺失结果纠偏]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/DoubleDiagonal-inventory-correction|利用四格预约率的库存干扰对照估计]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/多值纵向策略的倾向建模与靶向回溯|多值纵向策略的倾向建模与靶向回溯]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用多项RCT扣除对照噪声估计观察偏差|用多项RCT扣除对照噪声估计观察偏差]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/按实际抽样分布中心化多档动作|按实际抽样分布中心化多档动作]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/按剩余有效成本约束多档探索|按剩余有效成本约束多档探索]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/网络干扰下自身与邻居暴露的加性分支|网络干扰下自身与邻居暴露的加性分支]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用代理偏差上界汇总多项处理效应|用代理偏差上界汇总多项处理效应]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/NetworkDesignRisk-干扰网络中的联合曝光与设计风险|干扰网络中的联合曝光与设计风险]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/OnsagerOPE-同样本奖励模型的早停与策略价值校正|同样本奖励模型的早停与策略价值校正]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/OnsagerOPE-同样本双稳健策略估值|只校正实际处理臂的双稳健估值]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/交叉拟合表格基础模型并审计倾向记忆|交叉拟合表格基础模型并审计倾向记忆]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/先学共同调整分数再确定非负多结局目标|先学共同调整分数再确定非负多结局目标]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/在条件随机化的每次重复中重学复合目标|在条件随机化的每次重复中重学复合目标]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/PolicyExposure-政策平均暴露目标|政策平均暴露目标]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/PolicyRisk-反馈偏移下的风险校准|反馈偏移下的风险校准]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/MultiLoggerIPS-自适应多来源倾向权重|自适应多来源倾向权重]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/LoggerAcquisition-按方差下降采购日志|按方差下降采购日志]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/JubileeOPE-隐藏分配开关对照|隐藏分配开关对照]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/把跨折选排名与估效应的随机矩联合校准|把跨折选排名与估效应的随机矩联合校准]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/以稀缺侧的可成交数比较双边随机化偏差与方差|以稀缺侧的可成交数比较双边随机化偏差与方差]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用获得资格的最低成本修正处理效应阈值|用获得资格的最低成本修正处理效应阈值]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用相邻协变量分箱给反事实均值设范围|用相邻协变量分箱给反事实均值设范围]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/按对照期指标贡献折算全站增量|按对照期指标贡献折算全站增量]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/带组内溢出的随机策略价值估计|带组内溢出的随机策略价值估计]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/固定估计目标的稳健 AIPW 对照|固定估计目标的稳健 AIPW 对照]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/带风险约束的多阶段分位数策略|带风险约束的多阶段分位数策略]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/分时窗路径回归加个体偏差校正|分时窗路径回归加个体偏差校正]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/按标签实际可见时间构造历史反馈|按标签实际可见时间构造历史反馈]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/RCIF-score|将训练样本影响传播到决策边界]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/RCIF-weights|按决策影响加权重拟合及非线性退化检查]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/ProjectedIV-projected-score|允许基线关联空间之外的IV残差去偏]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/SelectiveTrees-pruning-selection|把剪枝幸存纳入交互树的选择后推断]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/IMMD-Flow-orthogonal-target|先估计双稳健核目标，再优化干预结果分布]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/IMMD-Flow-nystrom-reuse|固定核目标的Nyström计算复用]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/PotentialEffectsInterval-summary-effect-bounds|由外部汇总统计约束的效果可行区间]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/带并列值的潜在结果极端耦合|带并列值的潜在结果极端耦合]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/病例内风险窗口的条件置换检验|病例内风险窗口的条件置换检验]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用多依从层工具变量校正条件效应偏差|用多依从层工具变量校正条件效应偏差]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/SubgroupMaxT-重叠人群的最大统计量校正|重叠人群的最大统计量校正]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/BacktrackingOT-用独立噪声约束审计反事实情景|用独立噪声约束审计反事实情景]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/保留试验短期结局并通过双桥迁移未处理趋势|保留试验短期结局并通过双桥迁移未处理趋势]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/ExcursionTD-连续目标策略段|连续目标策略段]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/GraphBanditPrune-因果图约束的探索剪枝|因果图约束的探索剪枝]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/EffectBlockTest-条件成对效应差检验|条件成对效应差检验]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用互不重叠的两组面板学习处理与结局因子|用互不重叠的两组面板学习处理与结局因子]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/合并处理档前先用原档位检验工具变量的必要条件|合并处理档前先用原档位检验工具变量的必要条件]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用中介密度比重建反事实分布并检查有效样本量|用中介密度比重建反事实分布并检查有效样本量]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/在局部投影中用工具固定共同混杂因素的整条路径|在局部投影中用工具固定共同混杂因素的整条路径]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/利用效应面连续性区分局部失效的工具变量|利用效应面连续性区分局部失效的工具变量]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/评估无探索稳态价值时同时校正动作暴露与上下文分布|评估无探索稳态价值时同时校正动作暴露与上下文分布]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/按策略是否依赖协变量给模拟价值转移留出误差|按策略是否依赖协变量给模拟价值转移留出误差]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用配对的均值与方差干预检验表示中的非线性依赖|用配对的均值与方差干预检验表示中的非线性依赖]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/先汇总去偏矩再求跨地点效应上下界|先汇总去偏矩再求跨地点效应上下界]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用处理前趋势和同暴露迁移拆分总效应|用处理前趋势和同暴露迁移拆分总效应]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/固定完整样本分组效应后用目标分布重新标准化|固定完整样本分组效应后用目标分布重新标准化]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/按候选效应反演交叉拟合的弱工具稳健检验|按候选效应反演交叉拟合的弱工具稳健检验]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/按完整事实记录组合局部响应约束求反事实界|按完整事实记录组合局部响应约束求反事实界]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/投影暴露与基准差的联合椭圆核查残余空间混杂|投影暴露与基准差的联合椭圆核查残余空间混杂]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/投影全部仍可能最小的假设放松方案|投影全部仍可能最小的假设放松方案]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/从二值边际及两两关联列举分层风险比的相容范围|从二值边际及两两关联列举分层风险比的相容范围]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/FedTrialATE-分处理臂拟合后按目标总体标准化|分处理臂拟合后按目标总体标准化]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/GraphSCM-用有历史地区的供体权重补全无历史地区|用有历史地区的供体权重补全无历史地区]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/处理单元权重偏离目标的诊断|处理单元权重偏离目标的诊断]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/按分层历史对照余额切换随机比例|按分层历史对照余额切换随机比例]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/跨单元留一的面板反事实区间|跨单元留一的面板反事实区间]]
- [[研究前沿/uplift模型迭代/02-可复用方法卡/用噪声校正矩识别稳定双向系统|用噪声校正矩识别稳定双向系统]]
<!-- 全库方法索引结束 -->
