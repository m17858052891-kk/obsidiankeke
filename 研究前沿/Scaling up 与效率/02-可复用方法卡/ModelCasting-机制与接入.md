---
type: "方法卡"
status: "待验证"
created: 2026-12-03
paper_id: "arxiv:2609.31975"
module_id: "modelcasting-method"
local_validation: "未运行"
---

# ModelCasting：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/ModelCasting/精读|Model Casting and Low-Parameter Gating: Towards More Sparsely Activated FFNs]]（v2）。先把SiLU负半轴置零并用自适应L1达到目标稀疏度，再用固定稀疏映射加低秩门控降低稀疏计算下界。理论FLOPs、FFN kernel和端到端速度必须分别看；改已有checkpoint与从头采用低参数门控也有不同容量代价。

## 输入、输出与采用边界

- 输入：已有门控FFN checkpoint与续训token，或从头按LoPA门控预训练的模型；指定目标激活零比例、低秩比例和续训预算。推理输入为单个token隐藏向量。。
- 输出：具有精确零激活的门控FFN权重与稀疏kernel；运行时先算门控，再跳过未激活神经元对应的up行/down列。。
- 耦合依赖：需要续训，不是免费后处理；门控先算完才能确定跳过集合。LoPA从头训练版需低秩中间RMSNorm、up分支第二激活并扩大hidden以保持参数量；已有模型Architecture Casting不加这两项也不扩hidden，参数减少。实际速度依赖稀疏Triton/AVX-512 kernel，主测batch1。
- 接入位置：门控MLP稀疏化及参数在密集控制路径和可跳过计算路径之间的分配。

## 计算与训练机制

标准门控FFN为W2[A(W1x)⊙W3x]。若后激活零比例s，W1仍需完整计算，理论成本HD+2(1−s)HD，速度上界3倍。Activation Casting把SiLU改为R-S+：x<0为0、x≥0仍为x·sigmoid(x)，尽量少扰动正侧；续训加入L1门控激活惩罚，λ按当前稀疏度是否达到目标乘/除1.03，达到可控的近90%零值。

LoPA把门控写为Gx+U RMSNorm(Vx)，G每行仅一个固定±1位置，避免纯低秩失去全部方向的线性映射能力；秩默认r=D/8。通过扩大hidden把省下的门控参数放到可稀疏执行的up/down矩阵，并在up输出加第二激活。这里实际含RMSNorm的表达已不只是一个线性G+UV矩阵，不能仅用矩阵秩论证全部网络表达能力。

已有模型的Architecture Casting交替选G每行最大残差位置/符号，再对W1−G做截断SVD，随后续训；不扩大hidden，故减少参数约21%。它与从头LoPA同参数扩宽的设置不可混作同一对照。所有续训对照沿相同4T预训练和后续预算，T约20token/参数；恢复换激活前NLL仍需额外1.5–2.75T以达90%稀疏，训练成本不可忽略。

## 效果证据和最小采用

表1 0.81B、总4T预训+4T中训+1T衰减：dense NLL2.145；Activation Casting89%稀疏NLL2.160(+.68%)、理论2.48倍；同参数LoPA89% NLL2.165(+.93%)、理论5.83倍；Architecture Casting减21%参数，NLL2.193(+2.20%)。表2同NLL、同总续训时LoPA75%稀疏理论3.2倍，对top-p/TEAL约1.3倍。图5 5.79B/batch1/FP32 GPU仅FFN，LoPA90%实测3.31倍；CPU端到端1.88倍；附录F.2 BF16 GPU FFN为2.41倍。§5.1报告短上下文Core-12下降0.4pp，Qwen1.7B下降1.6pp；表3已发布Qwen的Architecture Casting5T后NLL1.937 vs Activation1.875。

定位：§3.1–3.4 式1–5；§4；表1–3；§5.3图5；附录F.2图14；§5.1短上下文结果说明。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：可复用的结构对照是把始终密集的gate做轻、把容量分给可按样本跳过的支路；首验要同时对齐参数、续训token和真实延迟，比较原FFN、仅激活稀疏、低秩gate、固定稀疏+低秩gate。若有效batch下并集稀疏消失、实际时延不降或增益仅由更多续训解释，则不采用。

代码入口核验：所读正文未见公开代码仓库；本轮未运行续训或稀疏kernel。。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/ModelCasting-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/ModelCasting/精读|完整精读与原文]]
