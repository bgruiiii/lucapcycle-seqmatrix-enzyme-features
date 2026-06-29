# LucaPCycle Seq-Matrix Enzyme Feature Delivery Package

Date: 2026-06-29

This package summarizes the LucaPCycle `seq_matrix` M1+M2 enzyme feature export
for 195,743 UniProt enzyme sequences.

## Main Result

The full feature export passed local audit:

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

```text
M1      = embedding_pooled_vec  # ESM2-3B matrix branch pooled feature, 2560 dims
M2      = seq_pooled_vec        # sequence/BPE branch pooled feature, 1024 dims
fusion  = concat_pooled_vec     # fused M1+M2 representation, 512 dims
primary downstream feature = concat_pooled_vec
```

`prob` and `label` are retained only as audit fields. They are not downstream
enzyme features.

## Package Contents

```text
README.md
docs/TEACHER_REPORT.md
docs/FEATURE_SCHEMA.md
examples/sample20_feature_examples.md
examples/data/sample20_lucapcycle_embeddings.npz
examples/data/sample20_lucapcycle_feature_manifest.csv
examples/data/sample20_lucapcycle_feature_audit.json
examples/data/sample20_vector_preview_first8.csv
scripts/load_feature_shards_example.py
evidence/LUCAPCYCLE_SEQ_MATRIX_FEATURE_GATEF1_SAMPLE20_LOCAL_AUDIT_2026-06-28.md
evidence/LUCAPCYCLE_SEQ_MATRIX_FEATURE_GATEF2_PILOT100_LOCAL_AUDIT_2026-06-28.md
evidence/gateF3_FINAL_full_feature_return_FOR_LOCAL_AUDIT.md
```

## Data Location

The full data were generated on HPC at:

```text
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
```

The feature root contains 196 shard NPZ files plus per-shard manifests and audit
JSON files. Total output size reported by the final audit was `3.3G`.

The full NPZ shard files are not included in this lightweight GitHub package.
For sharing the actual arrays, use a release artifact, Git LFS, institutional
storage, or a data repository.

## Included Sample Data

The package includes the real Gate F1 sample20 NPZ and derived vector preview:

```text
examples/data/sample20_lucapcycle_embeddings.npz
examples/data/sample20_vector_preview_first8.csv
```

The Markdown example table is generated directly from this NPZ and shows the
first five numeric values of M1, M2, and fusion vectors for all 20 examples.
