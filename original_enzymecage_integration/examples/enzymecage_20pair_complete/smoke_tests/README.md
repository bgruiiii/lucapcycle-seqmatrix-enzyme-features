# Smoke Tests

This directory contains expected outputs for quick validation checks.

## Checks

1. Load `gvp_protein_feature.pt` with `torch.load()` and verify key count
2. Load `esm_node_feature.pt` with `torch.load()` and verify key count
3. Load `seq2feature.pkl` with `pickle.load()` and verify key count
4. Load `rxn2fp.pkl` with `pickle.load()` and verify key count
5. Load `reacting_center.pkl` with `pickle.load()` and verify key count
6. Load `lucapcycle_features_for_subset.npz` with `numpy.load()` and verify shapes
7. Verify all UIDs in pair table have corresponding features

## Note

A full one-batch forward smoke test requires the patched LucaPCycle loader,
which does not exist yet. This package is:
- `original-loader-ready`: all original EnzymeCAGE input files are present
- `lucapcycle-loader-pending`: LucaPCycle features are exported but the
  patched loader for integration is not yet implemented
