---
type: "方法卡"
status: "待验证"
created: 2026-12-02
paper_id: "arxiv:2611.41224"
local_validation: "未运行"
---

# lit-continual-learning：机制与接入

来源：[[研究前沿/模型自进化/01-论文原文与精读/lit-continual-learning/精读|LiT: Towards Efficient Training for Continual Learning Intelligence]]（v1）。固定随机稀疏权重坐标更新，替代低秩适配并减少连续任务遗忘。

## 输入、输出与采用边界

- 输入：冻结基座、目标矩阵、坐标预算、顺序任务。
- 输出：稀疏权重增量和更新模型。
- 耦合依赖：稀疏 autograd/SDDMM；等额学习率搜索；合并一致性
- 接入位置：离线连续训练的遗忘控制

## 计算与训练机制

**最小采用：**把一组 Transformer 线性层的 LoRA 更新替换为固定随机坐标增量，保持任务数据、总训练 token、候选预算和学习率搜索空间。接口为原激活→同形状激活；依赖可冻结权重、正确的稀疏 autograd/SDDMM、合并与未合并的一致性。

**整包采用：**作者仓库含 slime/Megatron 集成、Triton kernel、SGLang rollout、TRACE pipeline，接入成本明显高于思想层面的替换。仓库实际核对了 `delta_rl.py`、`delta_rl_kernels.py`、`delta_rl_selection.py`、TRACE 运行目录和测试目录的存在及 README；未运行测试，不能写作已复现。当前目标是离线增量训练/遗忘控制，尚无推荐线上收益证据。

## 效果证据和最小采用

TRACE 三个模型顺序学习 OP 62.15/65.97/67.35，LoRA 为 57.76/57.49/48.40；须连同学习率选择和预算口径阅读。

定位：§3，§4.1 Tables 1–3，§4.3 效率，附录种子分析。理论、模块消融、系统AB分别按原文范围理解；整体收益不归给未独立检验模块。

最小验证：固定两个顺序任务、模型和可训练参数预算，等额调学习率，对比 LoRA 与随机坐标更新；测 BWT、新任务分数、显存和端到端时间。若仅幸运坐标 seed 或更宽调参带来收益，则否决。

代码入口核验：作者链接实际可访问；已核对根目录、完整文件树和 README，未安装或运行。。未在本地运行。

[[研究前沿/模型自进化/03-实验假设与结果/lit-continual-learning-首个验证|实验假设与失败判据]] · [[研究前沿/模型自进化/01-论文原文与精读/lit-continual-learning/精读|完整精读与原文]]
