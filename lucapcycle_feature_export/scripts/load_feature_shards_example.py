#!/usr/bin/env python3
"""Minimal example for loading LucaPCycle feature shards.

Usage:
    python scripts/load_feature_shards_example.py \
        /path/to/gateF3_full195743_embeddings_20260628_195812 \
        concat_pooled_vec

For full-scale training, consider streaming shards instead of concatenating all
features into RAM.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np


VALID_KEYS = {
    "embedding_pooled_vec",
    "seq_pooled_vec",
    "concat_pooled_vec",
}


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: load_feature_shards_example.py FEATURE_ROOT FEATURE_KEY")
        return 2

    root = Path(sys.argv[1])
    feature_key = sys.argv[2]
    if feature_key not in VALID_KEYS:
        print(f"feature_key must be one of: {sorted(VALID_KEYS)}")
        return 2

    shard_dir = root / "outputs" / "shards"
    shard_paths = sorted(shard_dir.glob("shard_*.npz"))
    shard_paths = [p for p in shard_paths if not p.name.endswith("_audit.npz")]
    if not shard_paths:
        print(f"no shard npz files found under {shard_dir}")
        return 1

    uids = []
    arrays = []
    for path in shard_paths:
        data = np.load(path, allow_pickle=True)
        uids.extend([str(x).lstrip(">") for x in data["uids"].tolist()])
        arrays.append(np.asarray(data[feature_key], dtype=np.float32))

    features = np.concatenate(arrays, axis=0)
    print("feature_key:", feature_key)
    print("num_shards:", len(shard_paths))
    print("uids:", len(uids))
    print("features_shape:", features.shape)
    print("features_dtype:", features.dtype)
    print("finite:", bool(np.isfinite(features).all()))
    print("std:", float(np.nanstd(features)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

