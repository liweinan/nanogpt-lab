# 阶段 2：精读 nanoGPT

在宿主机打开 `nanoGPT/`，容器挂载同一份代码，改完即可 `docker compose run` 验证。

## 阅读顺序

| 顺序 | 文件 | 关注点 |
|------|------|--------|
| 1 | `data/shakespeare_char/prepare.py` | 原文 → 字符表 → `train.bin`/`val.bin` |
| 2 | `train.py` 数据加载段 | `B,T`、从 bin 取 batch、label 右移一位 |
| 3 | `model.py` | `CausalSelfAttention` / `MLP` / `Block` / `GPT` |
| 4 | `train.py` 训练循环 | optimizer、eval、checkpoint、`out_dir` |
| 5 | `sample.py` | temperature、top-k、从 checkpoint 生成 |

## 建议动手改（每次只改一处）

1. `--max_iters` 300 → 800，看 val loss
2. `--n_layer` 4 → 2，看速度与质量
3. `--block_size` 64 → 128（内存不够就改回）
4. `sample.py` 里改 `temperature`（如 0.8 vs 1.2）

记录到 `notes/experiment-log.md`。

## 验收

- [ ] 能口述 GPT 前向数据流
- [ ] 独立改过超参并解释现象
