# LucaPCycle Feature Export

This folder contains the completed LucaPCycle `seq_matrix` M1/M2/fusion enzyme
feature export package.

## Contents

```text
docs/
  FEATURE_SCHEMA.md
  TEACHER_REPORT.md
evidence/
  LUCAPCYCLE_SEQ_MATRIX_FEATURE_GATEF1_SAMPLE20_LOCAL_AUDIT_2026-06-28.md
  LUCAPCYCLE_SEQ_MATRIX_FEATURE_GATEF2_PILOT100_LOCAL_AUDIT_2026-06-28.md
  gateF3_FINAL_full_feature_return_FOR_LOCAL_AUDIT.md
examples/
  sample20_feature_examples.md
  data/
    sample20_lucapcycle_embeddings.npz
    sample20_lucapcycle_feature_manifest.csv
    sample20_lucapcycle_feature_audit.json
    sample20_vector_preview_first8.csv
scripts/
  load_feature_shards_example.py
```

## Feature Keys

| Name | NPZ key | Shape |
|---|---|---:|
| M1 | `embedding_pooled_vec` | `(N, 2560)` |
| M2 | `seq_pooled_vec` | `(N, 1024)` |
| fusion | `concat_pooled_vec` | `(N, 512)` |

Use `concat_pooled_vec` as the recommended first downstream feature unless the
teacher chooses M1 or M2 for an ablation.

## Full Data

Full HPC feature root:

```text
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
```

The full feature root contains 196 shards and is not included in this GitHub
package.

