# EnzymeCAGE 20-Pair Complete Example Package

Date: 2026-06-29

## Overview

This package contains 20 reaction-enzyme pairs across 5 reaction groups,
with complete feature coverage for original EnzymeCAGE and planned LucaPCycle integration.

## Structure

- `pair_table/` - Selected reaction-enzyme pairs
- `enzyme_features/` - All enzyme-side features (GVP, ESM, LucaPCycle)
- `reaction_features/` - All reaction-side features (DRFP, reacting center, conformations)
- `splits/` - Train/valid/test splits by reaction group
- `configs/` - YAML configs for original and LucaPCycle-append training
- `smoke_tests/` - Expected validation checks

## Splits

- Train: 12 rows (3 reaction groups)
- Valid: 4 rows (1 reaction groups)
- Test: 4 rows (1 reaction groups)

## Feature Summary

| Feature | Source | Count |
|---|---|---:|
| GVP protein | gvp_protein_feature.pt | 20 |
| ESM sequence | seq2feature.pkl | 20 |
| ESM pocket-node | esm_node_feature.pt | 20 |
| LucaPCycle M1+M2+fusion | lucapcycle_features_for_subset.npz | 20 |
| DRFP | rxn2fp.pkl | 5 |
| Reacting center | reacting_center.pkl | 20 |
| Molecule SDF | molecule_conformation/ | 17 |

## Package Status

- **original-loader-ready**: All original EnzymeCAGE input files included
- **lucapcycle-loader-pending**: LucaPCycle features exported, patched loader not yet implemented
- **local-light-validation-pass**: CSV / NPZ / pickle coverage and config paths
  were checked after transfer

## Notes

- See `AUDIT.md` for detailed feature coverage and shape checks
- See `smoke_tests/` for validation procedures
- Do not use LucaPCycle `prob` or `label` as downstream features
- `reaction_features/reacting_center/reacting_center.pkl` is normalized for the
  original EnzymeCAGE loader; `reacting_center_rich_dict.pkl` preserves the
  richer returned metadata
