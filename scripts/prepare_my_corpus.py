#!/usr/bin/env python3
"""Prepare data/my_corpus/input.txt into nanoGPT data/my_corpus bins."""
from __future__ import annotations

import os
import pickle
import shutil
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "my_corpus" / "input.txt"
DST = ROOT / "nanoGPT" / "data" / "my_corpus"


def main() -> None:
    assert SRC.exists(), f"missing corpus: {SRC}"
    DST.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST / "input.txt")

    data = SRC.read_text(encoding="utf-8")
    chars = sorted(set(data))
    stoi = {ch: i for i, ch in enumerate(chars)}
    itos = {i: ch for i, ch in enumerate(chars)}
    encode = lambda s: [stoi[c] for c in s]

    n = len(data)
    train_ids = np.array(encode(data[: int(n * 0.9)]), dtype=np.uint16)
    val_ids = np.array(encode(data[int(n * 0.9) :]), dtype=np.uint16)
    train_ids.tofile(DST / "train.bin")
    val_ids.tofile(DST / "val.bin")
    with open(DST / "meta.pkl", "wb") as f:
        pickle.dump({"vocab_size": len(chars), "itos": itos, "stoi": stoi}, f)

    print(f"chars={len(chars)} train={len(train_ids)} val={len(val_ids)}")
    print(f"wrote {DST}")


if __name__ == "__main__":
    main()
