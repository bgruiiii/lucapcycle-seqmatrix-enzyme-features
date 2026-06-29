# LucaPCycle Seq-Matrix Feature Gate F1 Sample20 Local Audit

Date: 2026-06-28

Reviewed file:

```text
custom/docs/enzyme_feature_expansion/gateF1_sample20_FULL_RETURN_FOR_LOCAL_AUDIT.md
```

## Verdict

```text
FEATURE_GATEF1_SAMPLE20_LOCAL_AUDIT_STATUS=PASS
PREDICTION_CSV_USED_AS_FEATURE=no
M1_FEATURE_PRESENT=yes
M2_FEATURE_PRESENT=yes
FUSION_FEATURE_PRESENT=yes
RECOMMENDED_DOWNSTREAM_FEATURE=concat_pooled_vec
READY_FOR_F2_SAMPLE_FEATURE_EXPORT=yes_with_wrapper_threshold_fix
```

## Evidence

Slurm job:

```text
JOB=116149021
State=COMPLETED
ExitCode=0:0
Elapsed=00:03:45
stderr_size_bytes=0
```

Mandatory NPZ keys:

```text
npz_keys:
uids
seqs
prob
label
concat_pooled_vec
embedding_pooled_vec
seq_pooled_vec
seq_matrix_max
seq_matrix_mean
embedding_matrix_max
embedding_matrix_mean
```

Required enzyme features:

```text
M1_feature_key=embedding_pooled_vec
M1_shape=(20, 2560)
M1_dtype=float32
M1_finite_all=True
M1_nan_count=0
M1_inf_count=0
M1_std=0.2285534292459488

M2_feature_key=seq_pooled_vec
M2_shape=(20, 1024)
M2_dtype=float32
M2_finite_all=True
M2_nan_count=0
M2_inf_count=0
M2_std=0.8782540559768677

fusion_feature_key=concat_pooled_vec
fusion_shape=(20, 512)
fusion_dtype=float32
fusion_finite_all=True
fusion_nan_count=0
fusion_inf_count=0
fusion_std=0.7894189953804016
```

Optional audit features are also present:

```text
seq_matrix_max: (20, 1024), float32, finite=True
seq_matrix_mean: (20, 1024), float32, finite=True
embedding_matrix_max: (20, 2560), float32, finite=True
embedding_matrix_mean: (20, 2560), float32, finite=True
```

UID and prediction alignment:

```text
uids_count=20
uids_unique=20
uid_order_matches_sample_manifest=True
uid_set_matches_sample_manifest=True
gate2_prob_alignment_count=20
gate2_prob_max_abs_diff=5.587935411263678e-09
gate2_label_all_match=True
prob_label_are_audit_fields_only=yes
```

Route evidence:

```text
official Encoder used=yes
official BatchConverter used=yes
ESM2-3B matrix branch used=yes
model called with return_embedding=True
custom hook/monkeypatch/subclass used=no
manual tokenization used=no
seq_encoder-only route used=no
official source modified=no
```

Output artifacts:

```text
NPZ=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF1_sample20_embeddings_20260628_183911/outputs/sample20_lucapcycle_embeddings.npz
NPZ_sha256=212470d25b6477b2a806d354587e3a01be626bd123b49b4139ae51fc19f9780f
manifest=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF1_sample20_embeddings_20260628_183911/outputs/sample20_lucapcycle_feature_manifest.csv
audit_json=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF1_sample20_embeddings_20260628_183911/outputs/sample20_lucapcycle_feature_audit.json
wrapper=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF1_sample20_embeddings_20260628_183911/scripts/export_sample20_embeddings.py
```

## Local Interpretation

This Gate F1 output is the desired enzyme feature artifact, not the previous
prediction-only CSV. The three required feature matrices are present and are
high-dimensional numeric arrays suitable for downstream model input:

```text
embedding_pooled_vec = M1 / ESM2 matrix branch feature
seq_pooled_vec = M2 / sequence-BPE branch feature
concat_pooled_vec = M1+M2 fusion feature
```

Use `concat_pooled_vec` as the primary downstream enzyme feature unless the
teacher specifically requests separate branch features. Keep M1 and M2 arrays
for audit and ablation.

## Required Fix Before F2 / Full Feature Export

The wrapper computes audit labels with:

```text
label_val = 1 if prob_val >= 0.5 else 0
```

The official prediction route used threshold `0.2`. This does not affect
`embedding_pooled_vec`, `seq_pooled_vec`, or `concat_pooled_vec`, and it did not
change Gate F1 because all sample20 labels are 0. However, future F2/full
feature export wrappers must compute any audit `label` using the official
threshold:

```text
label_val = 1 if prob_val >= 0.2 else 0
```

or use `lucapcycle_args.threshold` after setting it to `0.2`.

## Final Decision

```text
FEATURE_GATEF1_SAMPLE20_LOCAL_AUDIT_STATUS=PASS
M1_M2_FUSION_FEATURES_CONFIRMED=yes
TRAINING_USABLE_ENZYME_FEATURE_CONFIRMED=yes
NEXT_STEP=F2 small example feature export with threshold fix
DO_NOT_RUN_FULL_UNTIL_F2_TEACHER_SAMPLE_REVIEWED=yes
```
