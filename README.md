# LucaPCycle Features + Original EnzymeCAGE Integration

Date: 2026-06-29

This repository contains two related deliverables:

1. `lucapcycle_feature_export/`
   The completed LucaPCycle `seq_matrix` M1/M2/fusion enzyme feature export and
   audit package.

2. `original_enzymecage_integration/`
   The teacher-facing report and example package for adding LucaPCycle
   enzyme features to the original EnzymeCAGE training workflow.

The current EnzymeCAGE integration target is the original EnzymeCAGE model
line. It is not the archived `bio_vector` / R3 retrieval training line.

## Repository Map

```text
lucapcycle-seqmatrix-enzyme-features/
  README.md
  lucapcycle_feature_export/
    README.md
    docs/
    evidence/
    examples/
    scripts/
  original_enzymecage_integration/
    README.md
    docs/
    code_appendix/
    evidence/
    examples/
    scripts/
```

## LucaPCycle Feature Export

Location:

```text
lucapcycle_feature_export/
```

Main result:

```text
FULL_FEATURE_SHARDS_STATUS=PASS
FULL_FEATURE_INDEPENDENT_VALIDATION_STATUS=PASS
expected_rows=195743
actual_total_rows=195743
completed_shards=196
failed_shards=0
missing_shards=0
```

Feature keys:

| Name | NPZ key | Shape |
|---|---|---:|
| M1 | `embedding_pooled_vec` | `(N, 2560)` |
| M2 | `seq_pooled_vec` | `(N, 1024)` |
| fusion | `concat_pooled_vec` | `(N, 512)` |

Recommended first downstream feature:

```text
concat_pooled_vec
```

`prob` and `label` are audit fields only. They are not downstream EnzymeCAGE
training features.

Full data location on HPC:

```text
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
```

The full `3.3G` feature root is not included in this lightweight GitHub
package.

## Original EnzymeCAGE Integration

Location:

```text
original_enzymecage_integration/
```

This module contains:

- a complete teacher-facing report;
- original EnzymeCAGE training-code appendix;
- source-code pitfall audit;
- proposed LucaPCycle integration points;
- training strategy and ablation recommendations;
- joined evidence examples;
- the HPC request and returned complete 20-pair example package.

Current status:

```text
The joined evidence examples are real, but they are not train-ready.
The complete 20-pair EnzymeCAGE example has been returned from HPC and passed
local structural smoke validation.
Full PyG forward validation still requires torch, torch_geometric, rdkit, and
the patched LucaPCycle loader/model.
```

The HPC request to generate the complete example is:

```text
original_enzymecage_integration/docs/HPC_20PAIR_COMPLETE_ENZYMECAGE_EXAMPLE_REQUEST_2026-06-29.md
```

Returned archive checksum retained for audit:

```text
enzymecage_20pair_complete_20260629.tar.gz.sha256
```

Unpacked target:

```text
original_enzymecage_integration/examples/enzymecage_20pair_complete/
```

## Quick Checks

Load the current joined evidence example:

```bash
python3 original_enzymecage_integration/scripts/load_joined_overlap5_example.py
```

Run the 20-pair structural smoke test:

```bash
python3 original_enzymecage_integration/scripts/smoke_test_enzymecage_20pair_complete.py
```

The second command should pass structural checks. It does not run the full
PyTorch Geometric forward pass.
