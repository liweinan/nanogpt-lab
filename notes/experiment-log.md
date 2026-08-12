# 实验日志

| 日期 | 命令/配置 | 关键超参 | train/val loss | 备注 |
|------|-----------|---------|----------------|------|
| 2026-08-12 | `./scripts/first_run.sh` | cpu, n_layer=4, n_embd=128, max_iters=300 | ~2.32 @ iter 300 | 采样见 `out/shakespeare-char` |
| 2026-08-12 | `./scripts/run_my_corpus.sh` | cpu, n_layer=2, n_embd=64, max_iters=200 | train 1.87 / val 1.87 | `out/my-corpus` |
| | `config/train_play.py` | 更小网 + 400 iter，自行对比 | | 阶段 2 调参练习 |
