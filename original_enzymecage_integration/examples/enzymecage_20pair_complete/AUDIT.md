# EnzymeCAGE 20-Pair Complete Package Audit

Date: 2026-06-29

## Source Paths

| Item | Path |
|---|---|
| DATA_ROOT | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL |
| PAIRS_CSV | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/tables/reaction_enzyme_pairs.csv |
| RXN_FEAT_NPZ | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/features/reaction/reaction_features.npz |
| RXN_META_JSONL | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/features/reaction/reaction_feature_metadata.jsonl |
| MOLECULES_CSV | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/features/reaction/molecules.csv |
| SDF_DIR | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/features/reaction/molecule_conformation |
| GVP_SHARD_DIR | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/features/enzyme/gvp_pocket_features/shards |
| ESM_C_DIR | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/features/enzyme/esm_c_features |
| POCKET_INFO_CSV | /public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL/features/enzyme/pocket_info.csv |
| LUCA_ROOT | /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812 |
| LUCA_SHARD_DIR | /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/outputs/shards |

## Selected Rows

- Total pairs: 20
- Train: 12 (3 reaction groups)
- Valid: 4 (1 reaction group)
- Test: 4 (1 reaction group)

## Reaction Groups

- Group 0 (split=train): RHEA=10036, 4 pairs (1 pos + 3 neg)
  - CANO_RXN_SMILES: `COc1cc(CO)ccc1O.O=O>>COc1cc(C=O)ccc1O.OO`
- Group 1 (split=train): RHEA=10044, 4 pairs (1 pos + 3 neg)
  - CANO_RXN_SMILES: `NC(=O)c1ccc[n+]([C@@H]2O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]3O[C@@H](n4cnc5c(N)ncnc5...`
- Group 2 (split=train): RHEA=10052, 4 pairs (1 pos + 3 neg)
  - CANO_RXN_SMILES: `CC(C)C[C@@H](O)C(=O)O.NC(=O)c1ccc[n+]([C@@H]2O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]3O...`
- Group 3 (split=valid): RHEA=10082, 4 pairs (1 pos + 3 neg)
  - CANO_RXN_SMILES: `NC(=O)C1=CN([C@@H]2O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]3O[C@@H](n4cnc5c(N)ncnc54)[C...`
- Group 4 (split=test): RHEA=10124, 4 pairs (1 pos + 3 neg)
  - CANO_RXN_SMILES: `CC(=O)Cc1ccccc1.NC(=O)C1=CN([C@@H]2O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]3O[C@@H](n4c...`

## Enzyme Count

- Unique UIDs: 20

## Feature Coverage

| Feature | Pass | Fail | Total |
|---|---:|---:|---:|
| GVP | 20 | 0 | 20 |
| ESM sequence | 20 | 0 | 20 |
| ESM pocket-node | 20 | 0 | 20 |
| LucaPCycle | 20 | 0 | 20 |

## Reaction Coverage

| Feature | Pass | Fail | Total |
|---|---:|---:|---:|
| DRFP | 5 | 0 | 5 |
| Reacting center | 5 | 0 | 5 |
| Molecule conformation (SDF) | 17 | 0 | 17 |

## Shape Checks

| File | Key | Shape |
|---|---|---|
| lucapcycle NPZ | embedding_pooled_vec | (20, 2560) |
| lucapcycle NPZ | seq_pooled_vec | (20, 1024) |
| lucapcycle NPZ | concat_pooled_vec | (20, 512) |
| esm_node_feature.pt | per-UID tensor | (N_nodes, 1152) |
| seq2feature.pkl | per-UID array | (1152,) |
| rxn2fp.pkl | per-reaction array | (2048,) |
| gvp_protein_feature.pt | per-UID tuple | 7-element tuple (coords, types, features, orientations, edge_index, edge_features, edge_orientations) |

## Node Alignment

- GVP node count == ESM pocket-node rows: 20 aligned, 0 mismatch
  - A0A0B5L781: GVP nodes=40, ESM-PN nodes=40, match=True
  - A3NQ54: GVP nodes=41, ESM-PN nodes=41, match=True
  - B1MCE8: GVP nodes=37, ESM-PN nodes=37, match=True
  - B2TZ12: GVP nodes=43, ESM-PN nodes=43, match=True
  - B5XNX5: GVP nodes=40, ESM-PN nodes=40, match=True
  - B8G9X9: GVP nodes=20, ESM-PN nodes=20, match=True
  - C4Z0J8: GVP nodes=17, ESM-PN nodes=17, match=True
  - C5A628: GVP nodes=19, ESM-PN nodes=19, match=True
  - C7CM35: GVP nodes=18, ESM-PN nodes=18, match=True
  - O00092: GVP nodes=12, ESM-PN nodes=12, match=True
  - O57830: GVP nodes=56, ESM-PN nodes=56, match=True
  - P17584: GVP nodes=26, ESM-PN nodes=26, match=True
  - P56216: GVP nodes=99, ESM-PN nodes=99, match=True
  - P57793: GVP nodes=67, ESM-PN nodes=67, match=True
  - Q47PU3: GVP nodes=96, ESM-PN nodes=96, match=True
  - Q73VI1: GVP nodes=6, ESM-PN nodes=6, match=True
  - Q824S8: GVP nodes=27, ESM-PN nodes=27, match=True
  - Q88CW7: GVP nodes=49, ESM-PN nodes=49, match=True
  - Q8F6I3: GVP nodes=57, ESM-PN nodes=57, match=True
  - Q937L4: GVP nodes=68, ESM-PN nodes=68, match=True

## GVP Feature Structure

Each UID maps to a 7-element tuple:
- `[0]` coords: `(N_nodes, 3)` float32 — node 3D coordinates
- `[1]` node_types: `(N_nodes,)` int64 — amino acid type indices
- `[2]` node_features: `(N_nodes, 6)` float32 — chemical features
- `[3]` orientations: `(N_nodes, 3, 3)` float32 — rotation matrices
- `[4]` edge_index: `(2, N_edges)` int64 — graph connectivity
- `[5]` edge_features: `(N_edges, 32)` float32 — edge features
- `[6]` edge_orientations: `(N_edges, 1, 3)` float32 — edge orientations

## Dropped Rows

No rows were explicitly dropped. Reaction groups that failed coverage checks were simply not selected.

## File Sizes

- Package total: 8.0M

## Package Status

- **original-loader-ready**: all original EnzymeCAGE input files are present and config paths point to them
- **lucapcycle-loader-pending**: LucaPCycle features are exported but the patched EnzymeCAGE loader for integration does not exist yet

## Local Post-Transfer Normalization

After transfer to the local GitHub package, `reaction_features/reacting_center/reacting_center.pkl`
was normalized for original EnzymeCAGE loader compatibility.

Original returned rich file:

```text
reaction_features/reacting_center/reacting_center_rich_dict.pkl
```

Loader-compatible file:

```text
reaction_features/reacting_center/reacting_center.pkl
```

The loader-compatible file maps:

```text
CANO_RXN_SMILES -> (substrate_reacting_center_indices, product_reacting_center_indices)
```

This matches the original `enzymecage/dataset/geometric.py::_generate_reacting_center`
expectation.

Local structural validation also confirmed:

- split rows: train 12, valid 4, test 4;
- pair table rows: 20;
- LucaPCycle NPZ shapes: M1 `(20, 2560)`, M2 `(20, 1024)`, fusion `(20, 512)`;
- all LucaPCycle numeric arrays are finite;
- all config paths exist relative to this package root.

Full PyTorch Geometric dataset-load / forward smoke test was not run locally
because this lightweight local environment does not have `torch`,
`torch_geometric`, or `rdkit` installed. The package remains
`original-loader-ready` by file coverage and config-path validation, and
`lucapcycle-loader-pending` until the patched loader/model exists.
