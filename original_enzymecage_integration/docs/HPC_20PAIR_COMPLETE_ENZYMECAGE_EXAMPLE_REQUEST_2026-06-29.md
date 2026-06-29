# HPC 20-Pair Complete EnzymeCAGE Example Request

Date: 2026-06-29

## Copy-Paste Prompt For The HPC-Side AI

You are working on the HPC side. Please build a small, complete,
original-EnzymeCAGE-compatible example package for teacher review.

The package should contain about 20 reaction-enzyme pairs. The key requirement
is not just that the rows exist, but that every selected pair has all feature
modalities needed for the planned EnzymeCAGE + LucaPCycle integration:

- reaction table row;
- reaction DRFP feature;
- reaction-center feature;
- molecule conformation files needed by that reaction;
- enzyme GVP feature;
- enzyme sequence-level ESM feature;
- enzyme pocket-node ESM feature aligned to GVP nodes;
- LucaPCycle M1 feature;
- LucaPCycle M2 feature;
- LucaPCycle fusion feature.

This package is for original EnzymeCAGE integration, not for continuing the
archived `bio_vector` / R3 retrieval model line.

## Source Paths

Use the available full-data assets on HPC.

Historical full-data workspace:

```text
/public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04
```

Full training data directory:

```text
/public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL
```

LucaPCycle full feature root:

```text
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
```

If the exact original EnzymeCAGE `gvp_protein_feature.pt`,
`esm_node_feature.pt`, `seq2feature.pkl`, `rxn2fp.pkl`, `reacting_center.pkl`,
or molecule conformation root lives in a different nearby directory, locate it
and record the resolved source path in `AUDIT.md`.

## Selection Logic

Please select approximately 20 rows with a retrieval-style structure:

```text
preferred: 5 reactions x 4 enzyme candidates per reaction = 20 pairs
minimum: 4 reactions x 4 enzyme candidates per reaction = 16 pairs
```

For each selected reaction group:

- include at least one positive `Label=1`;
- include at least one negative `Label=0`;
- prefer `1 positive + 3 negatives` or `2 positives + 2 negatives`;
- keep the same `CANO_RXN_SMILES` for all candidate enzymes in that group.

Split suggestion:

```text
train: 3 reaction groups, about 12 rows
valid: 1 reaction group, about 4 rows
test: 1 reaction group, about 4 rows
```

If only 4 suitable reaction groups are available, use:

```text
train: 2 groups
valid: 1 group
test: 1 group
```

Do not split one reaction group across train/valid/test. The goal is to keep
per-reaction AUC computable inside valid/test when possible.

## Required Feature Coverage Checks

For every candidate row, verify:

1. `UniprotID` exists in the original GVP feature mapping;
2. `UniprotID` exists in the original pocket-node ESM mapping;
3. GVP node count equals pocket-node ESM row count;
4. `sequence` exists in the original sequence-level ESM pickle;
5. `UniprotID` exists in the LucaPCycle full feature shards;
6. selected Luca arrays have shapes:
   - `embedding_pooled_vec`: `(2560,)`;
   - `seq_pooled_vec`: `(1024,)`;
   - `concat_pooled_vec`: `(512,)`;
7. `CANO_RXN_SMILES` exists in `rxn2fp.pkl`;
8. `CANO_RXN_SMILES` exists in `reacting_center.pkl`;
9. every molecule in the reaction exists in `mol2id.csv`;
10. required SDF files exist and can be copied.

Drop any row that fails one of these checks. Record dropped rows and reasons in
`AUDIT.md`.

## Required Output Structure

Please create this exact directory:

```text
enzymecage_20pair_complete_20260629/
  README.md
  AUDIT.md
  MANIFEST.sha256
  splits/
    train.csv
    valid.csv
    test.csv
  pair_table/
    pairs_20.csv
    pairs_20.jsonl
  enzyme_features/
    enzyme_metadata.csv
    gvp/
      gvp_protein_feature.pt
      gvp_feature_summary.csv
    esm_sequence/
      seq2feature.pkl
      esm_sequence_summary.csv
    esm_pocket_node/
      esm_node_feature.pt
      esm_pocket_node_summary.csv
    lucapcycle/
      lucapcycle_features_for_subset.npz
      lucapcycle_feature_manifest.csv
      lucapcycle_vector_preview_first8.csv
  reaction_features/
    reaction_metadata.csv
    drfp/
      rxn2fp.pkl
      drfp_summary.csv
    reacting_center/
      reacting_center.pkl
      reacting_center_summary.csv
    molecule_conformation/
      mol2id.csv
      *.sdf
  configs/
    train_subset_original_enzymecage.yaml
    train_subset_lucapcycle_append.yaml
  smoke_tests/
    README.md
    smoke_test_expected_checks.txt
```

This structure is intentionally organized by meaning:

- `pair_table/` shows the selected reaction-enzyme pairs;
- `enzyme_features/` contains all enzyme-side features, separated into GVP,
  ESM, and LucaPCycle;
- `reaction_features/` contains all reaction-side features;
- `splits/` and `configs/` make the package train-ready.

The config files should point to the categorized folders above. For example,
the original EnzymeCAGE config can point to:

```text
rxn_fp: reaction_features/drfp/rxn2fp.pkl
protein_gvp_feat: enzyme_features/gvp/gvp_protein_feature.pt
esm_mean_feature: enzyme_features/esm_sequence/seq2feature.pkl
esm_node_feature: enzyme_features/esm_pocket_node/esm_node_feature.pt
mol_conformation: reaction_features/molecule_conformation
reaction_center: reaction_features/reacting_center/reacting_center.pkl
train_path: splits/train.csv
valid_path: splits/valid.csv
test_path: splits/test.csv
```

The LucaPCycle-append config should include the same original paths plus:

```text
use_lucapcycle: true
lucapcycle_feature_path: enzyme_features/lucapcycle/lucapcycle_features_for_subset.npz
lucapcycle_feature_key: concat_pooled_vec
lucapcycle_input_dim: 512
lucapcycle_project_dim: 128
```

If these exact config keys are not yet implemented in the local code, still
include them as proposed config fields for the patched EnzymeCAGE loader.

## Required Table Columns

`pair_table/pairs_20.csv`, `splits/train.csv`, `splits/valid.csv`, and
`splits/test.csv` must include at least:

```text
example_id
split
reaction_group_id
UniprotID
sequence
CANO_RXN_SMILES
Label
```

Keep any additional original columns that are available and useful, such as
`RHEA_ID`, EC fields, organism fields, or source metadata.

## Required LucaPCycle NPZ Keys

`enzyme_features/lucapcycle/lucapcycle_features_for_subset.npz` must contain:

| Key | Shape |
|---|---:|
| `uniprot_id` | `(N_uid,)` |
| `embedding_pooled_vec` | `(N_uid, 2560)` |
| `seq_pooled_vec` | `(N_uid, 1024)` |
| `concat_pooled_vec` | `(N_uid, 512)` |

The UID order in `uniprot_id` must match the row order of the three feature
matrices.

Do not use LucaPCycle `prob` or `label` as downstream EnzymeCAGE training
features.

## Required Summary Files

Please create summary CSVs with enough information for local audit:

```text
enzyme_features/gvp/gvp_feature_summary.csv
enzyme_features/esm_sequence/esm_sequence_summary.csv
enzyme_features/esm_pocket_node/esm_pocket_node_summary.csv
enzyme_features/lucapcycle/lucapcycle_feature_manifest.csv
reaction_features/drfp/drfp_summary.csv
reaction_features/reacting_center/reacting_center_summary.csv
reaction_features/reaction_metadata.csv
```

Recommended columns:

- UID or reaction key;
- shape;
- dtype;
- source file;
- copied status;
- notes.

For `lucapcycle_vector_preview_first8.csv`, include the first 8 numeric values
of M1, M2, and fusion for each UID.

## Required Audit

`AUDIT.md` must include:

| Item | Required content |
|---|---|
| source paths | resolved full paths used on HPC |
| selected rows | total rows and split counts |
| reaction groups | reaction count, rows per reaction, label counts |
| enzyme count | unique UID count |
| feature coverage | pass/fail counts for GVP, ESM sequence, ESM pocket-node, LucaPCycle |
| reaction coverage | pass/fail counts for DRFP, reacting center, molecule conformation |
| shape checks | exact shapes for all feature files |
| node alignment | GVP node count equals pocket-node ESM rows for every UID |
| dropped rows | row IDs and reasons |
| file sizes | `du -sh` summary |
| archive hash | sha256 hash for final tarball |

## Packaging

Return:

```text
enzymecage_20pair_complete_20260629.tar.gz
enzymecage_20pair_complete_20260629.tar.gz.sha256
```

Target local directory after transfer:

```text
/home/a/EnzymeCAGE/custom/github_upload/lucapcycle-seqmatrix-enzyme-features/original_enzymecage_integration/examples/enzymecage_20pair_complete/
```

## Important Boundaries

- Do not include the full 3.3G LucaPCycle feature root.
- Do not include full 145607-row training data.
- Do not include archived R3 model outputs.
- Do not call the package train-ready unless all original EnzymeCAGE input
  files are included and the config paths point to them.
- If a true one-batch forward smoke test cannot be run because the patched
  LucaPCycle loader does not exist yet, mark the package as
  `original-loader-ready` plus `lucapcycle-loader-pending`, and explain why.
