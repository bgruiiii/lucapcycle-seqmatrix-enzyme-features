#!/usr/bin/env python3
"""Load the EnzymeCAGE + LucaPCycle joined evidence example."""

from pathlib import Path
import csv
import json

import numpy as np


MODULE_ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_DIR = MODULE_ROOT / "examples" / "joined_evidence_overlap5"


def main() -> None:
    metadata_path = EXAMPLE_DIR / "joined_overlap5_metadata.csv"
    features_path = EXAMPLE_DIR / "joined_overlap5_features.npz"
    summary_path = EXAMPLE_DIR / "joined_overlap5_summary.json"

    with open(metadata_path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        metadata_rows = list(reader)
        metadata_columns = reader.fieldnames or []
    arrays = np.load(features_path, allow_pickle=True)

    print(f"metadata_rows={len(metadata_rows)}")
    print(f"metadata_columns={metadata_columns}")

    for key in arrays.files:
        arr = arrays[key]
        print(f"{key}: shape={arr.shape}, dtype={arr.dtype}")

    if summary_path.exists():
        with open(summary_path, "r", encoding="utf-8") as handle:
            summary = json.load(handle)
        print(f"summary_keys={list(summary.keys())}")

    print()
    print("Boundary: this is joined evidence only, not a train-ready EnzymeCAGE subset.")


if __name__ == "__main__":
    main()
