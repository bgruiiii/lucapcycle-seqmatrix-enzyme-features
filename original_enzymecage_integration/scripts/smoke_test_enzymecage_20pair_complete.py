#!/usr/bin/env python3
"""Lightweight structural smoke test for the 20-pair EnzymeCAGE example.

This does not run the full PyTorch Geometric model. It checks the package
structure, split counts, LucaPCycle feature shapes, reacting-center format, and
config path validity.
"""

from pathlib import Path
import csv
import pickle
import sys

import numpy as np


MODULE_ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_DIR = MODULE_ROOT / "examples" / "enzymecage_20pair_complete"


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def read_simple_yaml(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if value in {"True", "true"}:
            data[key.strip()] = "true"
        elif value in {"False", "false"}:
            data[key.strip()] = "false"
        elif value in {"null", "None", ""}:
            data[key.strip()] = ""
        else:
            data[key.strip()] = value
    return data


def main() -> int:
    splits_dir = EXAMPLE_DIR / "splits"
    enzyme_dir = EXAMPLE_DIR / "enzyme_features"
    reaction_dir = EXAMPLE_DIR / "reaction_features"

    required_paths = [
        EXAMPLE_DIR / "AUDIT.md",
        splits_dir / "train.csv",
        splits_dir / "valid.csv",
        splits_dir / "test.csv",
        EXAMPLE_DIR / "pair_table" / "pairs_20.csv",
        enzyme_dir / "gvp" / "gvp_protein_feature.pt",
        enzyme_dir / "esm_sequence" / "seq2feature.pkl",
        enzyme_dir / "esm_pocket_node" / "esm_node_feature.pt",
        enzyme_dir / "lucapcycle" / "lucapcycle_features_for_subset.npz",
        reaction_dir / "drfp" / "rxn2fp.pkl",
        reaction_dir / "reacting_center" / "reacting_center.pkl",
        reaction_dir / "molecule_conformation" / "mol2id.csv",
        EXAMPLE_DIR / "configs" / "train_subset_original_enzymecage.yaml",
        EXAMPLE_DIR / "configs" / "train_subset_lucapcycle_append.yaml",
    ]

    missing = [path for path in required_paths if not path.exists()]
    if missing:
        print("20-pair EnzymeCAGE example is pending or incomplete.")
        for path in missing:
            print(f"missing: {path.relative_to(MODULE_ROOT)}")
        return 1

    split_counts = {
        "train": len(read_csv_rows(splits_dir / "train.csv")),
        "valid": len(read_csv_rows(splits_dir / "valid.csv")),
        "test": len(read_csv_rows(splits_dir / "test.csv")),
    }
    pair_rows = read_csv_rows(EXAMPLE_DIR / "pair_table" / "pairs_20.csv")

    expected_counts = {"train": 12, "valid": 4, "test": 4}
    if split_counts != expected_counts:
        print(f"unexpected split counts: {split_counts}")
        return 1
    if len(pair_rows) != 20:
        print(f"unexpected pair count: {len(pair_rows)}")
        return 1

    luca = np.load(enzyme_dir / "lucapcycle" / "lucapcycle_features_for_subset.npz", allow_pickle=True)
    expected_shapes = {
        "uniprot_id": (20,),
        "embedding_pooled_vec": (20, 2560),
        "seq_pooled_vec": (20, 1024),
        "concat_pooled_vec": (20, 512),
    }
    for key, shape in expected_shapes.items():
        if key not in luca.files:
            print(f"missing LucaPCycle key: {key}")
            return 1
        if tuple(luca[key].shape) != shape:
            print(f"bad shape for {key}: {luca[key].shape}, expected {shape}")
            return 1
        if np.issubdtype(luca[key].dtype, np.number) and not np.isfinite(luca[key]).all():
            print(f"non-finite values found in {key}")
            return 1

    with (reaction_dir / "reacting_center" / "reacting_center.pkl").open("rb") as handle:
        reacting_center = pickle.load(handle)
    for rxn in {row["CANO_RXN_SMILES"] for row in pair_rows}:
        value = reacting_center.get(rxn)
        if not (isinstance(value, tuple) and len(value) == 2):
            print(f"reacting_center is not loader-compatible for reaction: {rxn[:80]}")
            return 1

    for cfg_name in ["train_subset_original_enzymecage.yaml", "train_subset_lucapcycle_append.yaml"]:
        cfg = read_simple_yaml(EXAMPLE_DIR / "configs" / cfg_name)
        for key in [
            "train_path",
            "valid_path",
            "test_path",
            "rxn_fp",
            "protein_gvp_feat",
            "esm_mean_feature",
            "esm_node_feature",
            "mol_conformation",
            "reaction_center",
        ]:
            target = EXAMPLE_DIR / cfg[key]
            if not target.exists():
                print(f"config path missing in {cfg_name}: {key} -> {cfg[key]}")
                return 1

    print("20-pair EnzymeCAGE example structural smoke test: PASS")
    print(f"split_counts={split_counts}")
    print("luca_shapes={embedding_pooled_vec:(20,2560), seq_pooled_vec:(20,1024), concat_pooled_vec:(20,512)}")
    print("reacting_center_format=loader-compatible tuple")
    print("note=full PyG forward smoke test requires torch, torch_geometric, rdkit, and patched Luca loader")
    return 0


if __name__ == "__main__":
    sys.exit(main())
