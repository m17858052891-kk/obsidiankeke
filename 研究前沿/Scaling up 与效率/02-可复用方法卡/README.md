# Scaling up 与效率 · 可复用方法卡

[[研究前沿/Scaling up 与效率/README|Scaling up 与效率]]

<!-- 自动索引开始 -->
### 怎样分配数据、序列长度与计算预算

### 最小采用单元与证据

- [[研究前沿/Scaling up 与效率/01-论文原文与精读/Axia/精读#可复用机制|Axia｜扩模型时，怎样用有限训练次数选出更好的质量成本前沿？]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/CascadeRec-核心机制与验证|CascadeRec｜把更多推理预算给难样本，一定提高排序吗？]]
- [[研究前沿/动态等待与匹配决策/02-可复用方法卡/IntelligentDelivery-resource-value|Intelligent Delivery｜多一点算力应分给哪个请求？]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/Reliable-TFM-Scaling-核心机制与验证|Reliable-TFM-Scaling｜小算力实验挑出的容量分配能指导大算力吗？]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/DNA-核心机制与验证|DNA｜每层都更新用户长历史，怎样跟多候选共享算力？]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/AdaptiveBeamDiskANN-核心机制与验证|AdaptiveBeamDiskANN｜ANN 动态省平均时间，会不会把尾延迟拉长？]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/ModelCarving-核心机制与验证|ModelCarving｜固定训练算力时，序列主干的层级预算如何由训练决定？]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/USDB-核心机制与验证|USDB｜线上按用户读最近事件，训练怎样重放当时实际看见的历史？]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/LLaTTE-核心机制与验证|LLaTTE｜长历史要怎么选事件、怎么分配在线与异步算力？]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/OmniPreRank-机制与接入|OmniPreRank｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/MALLOC-机制与接入|MALLOC｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/vLLM-GR-机制与接入|vLLM-GR｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/PE_RL-机制与接入|PE_RL｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/collabbank-机制与接入|collabbank｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/less-memory-compression-机制与接入|less-memory-compression｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/kernel-tolerance-model-audit-机制与接入|kernel-tolerance-model-audit｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/ConformalCache-机制与接入|ConformalCache｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/RiRoPE-机制与接入|RiRoPE｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SparseRepairer-机制与接入|SparseRepairer｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/KVSeal-机制与接入|KVSeal｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SharedPrefixEviction-机制与接入|SharedPrefixEviction｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/AttnEx-机制与接入|AttnEx｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/CARVE-机制与接入|CARVE｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/AlignKV-机制与接入|AlignKV｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/DualBandAttention-机制与接入|DualBandAttention｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/PickPack-机制与接入|PickPack｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SealKV-机制与接入|SealKV｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SequenceLengthCompression-机制与接入|SequenceLengthCompression｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/CoptV2X-机制与接入|CoptV2X｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/GazeOnlyKD-机制与接入|GazeOnlyKD｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/FairDrift-机制与接入|FairDrift｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/LiSC-机制与接入|LiSC｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/CacheScout-机制与接入|CacheScout｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/ModelCasting-机制与接入|ModelCasting｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/EntroPack-机制与接入|EntroPack｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/HybridMatrixCompression-机制与接入|HybridMatrixCompression｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/PrefixLM-机制与接入|PrefixLM｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/DropKV-机制与接入|DropKV｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/moira-机制与接入|moira｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/mari-机制与接入|mari｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/siftmax-机制与接入|siftmax｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/yuanbao-reranker15-机制与接入|yuanbao-reranker15｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/Ledger召回预算分配-机制与接入|Ledger召回预算分配｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/在线自适应训练回本控制-机制与接入|在线自适应训练回本控制｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/JS2推测与agent调度联合-机制与接入|JS2推测与agent调度联合｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/IndexServe索引器拆分-机制与接入|IndexServe索引器拆分｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SoftContextRefinement-机制与接入|SoftContextRefinement｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/AnchorProceduralCompaction-机制与接入|AnchorProceduralCompaction｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/KD-Growth-蒸馏与扩容的受控归因-机制与接入|KD-Growth-蒸馏与扩容的受控归因｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/PLLC-任务保持的渐进潜变量压缩-机制与接入|PLLC-任务保持的渐进潜变量压缩｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SparseAttention-稀疏检索的表示下界-机制与接入|SparseAttention-稀疏检索的表示下界｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/FPGA-SCoPE-固定权重与任务掩码切换-机制与接入|FPGA-SCoPE-固定权重与任务掩码切换｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/QuantizedScaling-联合资源与误差反馈的成本边界-机制与接入|QuantizedScaling-联合资源与误差反馈的成本边界｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/AttentionLogitExplosion-机制与接入|AttentionLogitExplosion｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/BornAttention-机制与接入|BornAttention｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/ColPiPNN-机制与接入|ColPiPNN｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/AttentionStatisticalLimits-机制与接入|AttentionStatisticalLimits｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/VP-OBS-机制与接入|VP-OBS｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/FlashRetrieve-机制与接入|FlashRetrieve｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/GraphDDR-机制与接入|GraphDDR｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/BitAwareRetrievalScaling-机制与接入|BitAwareRetrievalScaling｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/FirePFN-机制与接入|FirePFN｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/RAPID-机制与接入|RAPID｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/LeVJEPAScaling-机制与接入|LeVJEPAScaling｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/VaSE-机制与接入|VaSE｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/KVGeometryBoundary-机制与接入|KVGeometryBoundary｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/CommitKV-机制与接入|CommitKV｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SiblingAttention-机制与接入|SiblingAttention｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/LoDAttention-机制与接入|LoDAttention｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/BitExactMaskAssignment-机制与接入|BitExactMaskAssignment｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/MSA2-机制与接入|MSA2｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/AOCL-机制与接入|AOCL｜机制、依赖与证据]]

- [[研究前沿/Scaling up 与效率/02-可复用方法卡/DWC-机制与接入|DWC｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/SparseFeatureScaling-机制与接入|SparseFeatureScaling｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/MaskedInputSoftQ-机制与接入|MaskedInputSoftQ｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/CalibratedVariancePropagation-机制与接入|CalibratedVariancePropagation｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/MultimodalMixtureScaling-机制与接入|MultimodalMixtureScaling｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/FLOPLatencyReversal-机制与接入|FLOPLatencyReversal｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/Tessera-机制与接入|Tessera｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/GALA-机制与接入|GALA｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/InjectedKnowledgeScaling-机制与接入|InjectedKnowledgeScaling｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/CalKVRepairAudit-机制与接入|CalKVRepairAudit｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/OGR-自条件规划与预测奖励边界|OGR｜自条件规划与预测奖励]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/QuadraticFeatureLearningScaling-机制与接入|QuadraticFeatureLearningScaling｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/ScalingQuadrupedWorldModels-机制与接入|ScalingQuadrupedWorldModels｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/TileKV-机制与接入|TileKV｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/RecScale-机制与接入|RecScale｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/PoissonAttentionInitialization-机制与接入|PoissonAttentionInitialization｜机制、依赖与证据]]
- [[研究前沿/Scaling up 与效率/02-可复用方法卡/MemoryLengthAwareStatePruning-机制与接入|MemoryLengthAwareStatePruning｜机制、依赖与证据]]

<!-- 自动索引结束 -->

<!-- 全库方法索引开始 -->
[[研究前沿/Scaling up 与效率/存量论文分层索引|按主读、储备与待核验找资料]]

- [[研究前沿/面向决策的履约建模/02-可复用方法卡/DFLNOL-frozen-layer|冻结神经优化层，以真实参数计决策损失]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/DFLNOL-edge-decoding|连续选边与可行离散执行的分开检验]]
- [[研究前沿/面向决策的履约建模/02-可复用方法卡/BatteryDFL-commit-replay|承诺用预测生成，履约成本用实况重算]]
<!-- 全库方法索引结束 -->
