# LucaPCycle Seq-Matrix M1+M2 Enzyme Feature Report

Date: 2026-06-29

## 1. Goal

The goal was to generate downstream training-ready enzyme features from amino
acid sequences using LucaPCycle `seq_matrix`, not merely prediction scores.

Earlier prediction CSV files contained only:

```text
seq_id, seq, prob, label
```

Those columns are final classifier outputs and are not suitable as enzyme
features. The final route therefore uses the LucaProt model's built-in
`return_embedding=True` output to export hidden representations.

## 2. From Sequence To Feature

Input:

```text
UniProt ID + amino acid sequence
```

Processing route:

```text
amino acid sequence
  -> official LucaPCycle Encoder
  -> official BatchConverter
  -> LucaProt seq_matrix model
  -> model(..., return_embedding=True)
  -> embedding_info
  -> exported pooled M1 / M2 / fusion feature arrays
```

No official LucaPCycle source file was modified. No training was executed. No
manual tokenization, model subclassing, monkey patching, or seq-encoder-only
route was used.

## 3. Feature Definitions

| Feature key | Name used here | Meaning | Per-protein shape | Full shape |
|---|---:|---|---:|---:|
| `embedding_pooled_vec` | M1 | ESM2-3B matrix branch pooled representation | `(2560,)` | `(195743, 2560)` |
| `seq_pooled_vec` | M2 | sequence/BPE branch pooled representation | `(1024,)` | `(195743, 1024)` |
| `concat_pooled_vec` | fusion | model-internal fused M1+M2 representation, final classifier input feature | `(512,)` | `(195743, 512)` |

Recommended downstream feature:

```text
concat_pooled_vec
```

M1 and M2 should also be retained for audit, ablation, and possible branch-level
analysis.

## 4. Full Export Summary

Final full export root on HPC:

```text
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
```

Full audit status:

```text
FULL_FEATURE_SHARDS_STATUS=PASS
FULL_FEATURE_INDEPENDENT_VALIDATION_STATUS=PASS
```

Coverage:

| Item | Value |
|---|---:|
| Expected rows | 195,743 |
| Actual rows | 195,743 |
| Shards | 196 |
| Failed shards | 0 |
| Missing shards | 0 |
| Duplicate UID count | 0 |
| UID order matches full manifest | True |
| Output size | 3.3G |

## 5. Full Feature Statistics

| Feature | Rows | Dim | dtype | NaN | Inf | Mean | Std | Min | Max |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| M1 `embedding_pooled_vec` | 195,743 | 2,560 | float32 | 0 | 0 | 0.002145 | 0.197037 | -3.582010 | 14.365100 |
| M2 `seq_pooled_vec` | 195,743 | 1,024 | float32 | 0 | 0 | 0.001064 | 0.878254 | -4.843460 | 5.140375 |
| fusion `concat_pooled_vec` | 195,743 | 512 | float32 | 0 | 0 | -0.030418 | 0.792384 | -1.000000 | 1.000000 |

Shard-level shapes:

```text
embedding_pooled_vec: [(1000, 2560), (743, 2560)]
seq_pooled_vec:       [(1000, 1024), (743, 1024)]
concat_pooled_vec:    [(1000, 512),  (743, 512)]
```

The `(743, D)` shape is the final partial shard:

```text
195743 = 195 * 1000 + 743
```

## 6. Why The Output Is Only 3.3G

The export stores one fixed-size pooled vector per protein for each feature key.
It does not store raw token-level ESM matrices.

Per protein:

```text
M1:     2560 float32
M2:     1024 float32
fusion:  512 float32
total:  4096 float32 values
```

Raw feature payload estimate:

```text
4096 values * 4 bytes * 195743 proteins ~= 3.2 GB
```

The measured output root size was `3.3G`, consistent with pooled features and
not with raw token-level matrices.

## 7. Validation Gates

| Gate | Scope | Status | Key result |
|---|---:|---|---|
| F1 | sample20 | PASS | M1 `(20,2560)`, M2 `(20,1024)`, fusion `(20,512)` |
| F2 | pilot100 | PASS | Threshold fixed to `0.2`; M1/M2/fusion present |
| F3 | full195743 | PASS | 196 shards, 195,743 rows, no missing/failed shards |

The final report also shows all worker jobs completed with `ExitCode=0:0`, and
worker stderr files were empty.

## 8. Interpretation

The final deliverable is a set of high-dimensional enzyme features:

```text
embedding_pooled_vec = M1 branch feature
seq_pooled_vec = M2 branch feature
concat_pooled_vec = recommended fused downstream feature
```

The `prob` and `label` arrays are preserved for alignment and sanity checks only.
They should not be used as enzyme features for downstream training.

## 9. Included 20-Sequence Example

This GitHub package includes a real sample20 artifact exported by the same
feature route:

```text
examples/data/sample20_lucapcycle_embeddings.npz
examples/data/sample20_lucapcycle_feature_manifest.csv
examples/data/sample20_lucapcycle_feature_audit.json
examples/data/sample20_vector_preview_first8.csv
```

The sample20 NPZ contains:

```text
embedding_pooled_vec: shape=(20,2560), dtype=float32
seq_pooled_vec:       shape=(20,1024), dtype=float32
concat_pooled_vec:    shape=(20,512),  dtype=float32
```

See `examples/sample20_feature_examples.md` for a compact table of all 20
examples and the first few numeric values from each M1, M2, and fusion vector.
