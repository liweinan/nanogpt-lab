# 阶段 0：黑盒跑通

## 代理

```bash
# 宿主机
export http_proxy=http://localhost:7890 https_proxy=http://localhost:7890

# 容器默认（compose 已设）
# http://host.docker.internal:7890
```

## 一键短训

```bash
cd /Users/weli/works/learns/nanogpt-lab
docker compose build
./scripts/first_run.sh
```

输出目录：`out/shakespeare-char/`

## 手动等价命令

```bash
docker compose run --rm lab python data/shakespeare_char/prepare.py
docker compose run --rm lab python train.py config/train_shakespeare_char.py \
  --device=cpu --compile=False --eval_iters=20 --log_interval=1 \
  --block_size=64 --batch_size=12 --n_layer=4 --n_head=4 --n_embd=128 \
  --max_iters=300 --lr_decay_iters=300 --dropout=0.0 \
  --out_dir=/workspace/out/shakespeare-char
docker compose run --rm lab python sample.py \
  --out_dir=/workspace/out/shakespeare-char --device=cpu \
  --num_samples=3 --max_new_tokens=200
```

## 验收

- train loss 总体下降
- `sample.py` 打出莎士比亚风格乱文（字符级、短训，质量差也正常）
