#!/usr/bin/env bash
# Black-box first run: prepare Shakespeare char data, short CPU train, sample.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

export CONTAINER_HTTP_PROXY="${CONTAINER_HTTP_PROXY:-http://host.docker.internal:7890}"
export CONTAINER_HTTPS_PROXY="${CONTAINER_HTTPS_PROXY:-http://host.docker.internal:7890}"

echo "==> prepare shakespeare_char"
docker compose run --rm lab python data/shakespeare_char/prepare.py

echo "==> short CPU train"
docker compose run --rm lab python train.py config/train_shakespeare_char.py \
  --device=cpu \
  --dtype=float32 \
  --compile=False \
  --eval_iters=20 \
  --log_interval=1 \
  --block_size=64 \
  --batch_size=12 \
  --n_layer=4 \
  --n_head=4 \
  --n_embd=128 \
  --max_iters=300 \
  --lr_decay_iters=300 \
  --dropout=0.0 \
  --out_dir=/workspace/out/shakespeare-char

echo "==> sample"
docker compose run --rm lab python sample.py \
  --out_dir=/workspace/out/shakespeare-char \
  --device=cpu \
  --num_samples=3 \
  --max_new_tokens=200

echo "==> done. checkpoints in out/shakespeare-char"
