# 阶段 1：零基础概念阶梯（必做）

按顺序看，每段能用自己的话复述一句即可。卡住就在本文件记下「未懂」。

## 1. micrograd — 训练在更新什么

- 视频：https://www.youtube.com/watch?v=VMj-3S1tku0 （The spelled-out intro to neural networks and backpropagation）
- 仓库（可选跟做）：https://github.com/karpathy/micrograd
- 带走一句话：训练 = 算 loss → 反传梯度 → 更新参数

本仓库已 clone 参考代码到 `refs/micrograd/`（只读参考，不要求改）。

## 2. makemore — 语言模型直觉

- 系列入口：https://karpathy.ai/zero-to-hero.html
- 建议先看第 1–2 集（字符级 bigram / MLP）
- 仓库：https://github.com/karpathy/makemore → `refs/makemore/`
- 带走一句话：模型在学「下一个字符/词的概率」

## 3. Let's build GPT

- 视频：https://www.youtube.com/watch?v=kCc8FmEb1nY
- 对照本目录 `nanoGPT/` 的 `model.py` / `train.py`
- 带走一句话：Transformer block = Attn + MLP + residual + LN；GPT 做因果下一 token 预测

## 4. 论文（后置，当词典查）

- Attention Is All You Need §3.2
- GPT-2 论文架构段（Pre-Norm 等）

## 进度勾选

- [ ] micrograd 视频
- [ ] makemore 1–2
- [ ] Let's build GPT
- [ ] 能口述一次完整「数据 → loss → 更新」
