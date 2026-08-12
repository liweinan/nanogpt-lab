#!/usr/bin/env python3
"""Print GPT module shapes and parameter counts (phase 3 helper)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "nanoGPT"))

import torch
from model import GPT, GPTConfig


def main() -> None:
    config = GPTConfig(
        block_size=64,
        vocab_size=65,
        n_layer=4,
        n_head=4,
        n_embd=128,
        dropout=0.0,
        bias=False,
    )
    model = GPT(config)
    model.eval()

    batch_size, seq_len = 2, 64
    idx = torch.randint(0, config.vocab_size, (batch_size, seq_len))
    print(f"input idx: {tuple(idx.shape)}  (B, T)")

    with torch.no_grad():
        logits, loss = model(idx, targets=idx)
    print(f"logits:    {tuple(logits.shape)}  (B, T, vocab)")
    print(f"loss:      {float(loss):.4f} (teacher-forced, same idx as toy target)")

    total = 0
    print("\nparameters:")
    for name, param in model.named_parameters():
        count = param.numel()
        total += count
        print(f"  {name:40s} {tuple(param.shape)!s:20s} {count:>10,d}")
    print(f"\ntotal parameters: {total:,}")


if __name__ == "__main__":
    main()
