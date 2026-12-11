---
type: "方法卡"
status: "待验证"
created: 2026-12-07
paper_id: "arxiv:2612.02459"
module_id: "module:BornAttention:mechanism"
local_validation: "未运行"
---

# BornAttention：机制与接入

来源：[[研究前沿/Scaling up 与效率/01-论文原文与精读/BornAttention/精读|Born Attention is Linear: Exact Sub-Quadratic Attention and Constant-State Inference from Quantum Measurement]]（v1）。平方复内积对应有限维二阶特征映射，可把该算子精确写成常数状态递推；并不等价于softmax。

## 输入、输出与采用边界

- 输入：复数Q/K、value及可选遗忘衰减。
- 输出：递推attention输出。
- 耦合依赖：状态每头d²(dv+1)个实数，head维度平方成本；需重新训练或适配不同核。
- 接入位置：长司乘行为序列与低延迟状态维护的结构储备。

## 计算与训练机制

c(x)表示xx†；维护Z+=c(K)、M+=c(K)V^T，输出c(Q)^TM/(c(Q)^TZ+eps)。RoPE在密度矩阵中精确保持；加入指数遗忘仍为有限状态，但会损失远处检索。

采用边界：有限种子与小模型、128k仅两层；GLA通常更快。摘要跨巨大不同模型的比较不可作为同预算证据，最小采用单元是核+状态递推整套，不能只替换一个公式保证质量。

## 效果证据和最小采用

【代数/数值】递推与二次Born误差fp32约1e-6；不是与softmax相等。【小规模训练】表6同16k窗口loss Born4.284、加衰减3.630、softmax3.511；表7复数流1k Born4.564、softmax(Re)4.529、GLA4.482。作者单A100测前向交叉点16k–32k，d64变128k、d128未出现。

定位：§3–5、表6–7、附录表14定位及§8。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定token预算、宽度、训练量对照softmax、GLA、Born及Born+衰减；同时测远历史复制/候选识别与真实下一动作效果，扫head维度并统计端到端延迟。若GLA支配则不用。预算待确认，未运行。

代码入口核验：原文链接待静态核验；未执行。 原文代码线索：https://github.com/fla-org/flash-linear-attention。未在本地运行。

[[研究前沿/Scaling up 与效率/03-实验假设与结果/BornAttention-首个验证|实验假设与失败判据]] · [[研究前沿/Scaling up 与效率/01-论文原文与精读/BornAttention/精读|完整精读与原文]]
