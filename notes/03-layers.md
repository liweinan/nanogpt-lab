# 阶段 3：按层拆解

## 脚本

```bash
cd /Users/weli/works/learns/nanogpt-lab
docker compose run --rm lab python /workspace/scripts/inspect_shapes.py
```

对照输出看：

- `B, T` → logits `(B, T, vocab)`
- 各层参数名与 shape
- 总参数量（小模型应远小于 124M）

## 建议

1. 改 `inspect_shapes.py` 里的 `n_layer` / `n_embd`，重跑看参数量变化
2. 打开 `nanoGPT/model.py`，把打印出的名字对上 `CausalSelfAttention` / `MLP` / `Block`
