#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

docker compose run --rm lab python /workspace/scripts/prepare_my_corpus.py
docker compose run --rm lab python train.py config/train_my_corpus.py
docker compose run --rm lab python sample.py \
  --out_dir=/workspace/out/my-corpus \
  --device=cpu \
  --num_samples=2 \
  --max_new_tokens=120

echo "done: out/my-corpus"
