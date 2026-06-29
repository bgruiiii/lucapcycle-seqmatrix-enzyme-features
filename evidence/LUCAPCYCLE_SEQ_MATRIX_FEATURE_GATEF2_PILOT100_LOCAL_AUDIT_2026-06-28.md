# LucaPCycle Seq-Matrix Feature Gate F2 Pilot100 Local Audit

Date: 2026-06-28

Reviewed file:

```text
custom/docs/enzyme_feature_expansion/gateF2_pilot100_embeddings_REPORT.md
```

## Verdict

```text
FEATURE_GATEF2_PILOT100_LOCAL_AUDIT_STATUS=PASS
M1_FEATURE_PRESENT=yes
M2_FEATURE_PRESENT=yes
FUSION_FEATURE_PRESENT=yes
PREDICTION_CSV_USED_AS_FEATURE=no
LABEL_THRESHOLD_FIXED_TO_0.2=yes
RECOMMENDED_DOWNSTREAM_FEATURE=concat_pooled_vec
READY_FOR_FULL_FEATURE_EXPORT=yes
```

## Job / Boundary Evidence

```text
SLURM_JOB_ID=116149550
feature_export_exit_code=0
runtime_seconds=236
stderr_size_bytes=0
feature_export_executed=yes, pilot100 only
pilot1000_executed=no
full195743_executed=no
training_executed=no
official source modified=no
custom hook/monkeypatch/subclass used=no
manual tokenization used=no
seq_encoder-only route used=no
prediction_csv_used_as_feature=no
```

## Official Route Evidence

The report shows official source hashes unchanged:

```text
src/prediction_v2.py   00ae24d446aba2f69cec41646b4effa19cfd558c4da1dafd54dc5d35892581cf
src/encoder.py         84e176e65a1791237c8206dceffc9eb57a079ad48e20fc217dbd47c2a6805ed4
src/batch_converter.py 2d7d7186b5aad91c71b2a952ca07c6e053567b2b74aaf79327655fa77c5bc38e
src/utils.py           30aca74656e277ff7d154ffda1b5fb37695a9e53c2d2693498ae5e719b6aa460
```

The wrapper evidence shows:

```text
model(**batch_features, return_embedding=True)
label_val = 1 if prob_val >= threshold else 0
threshold=0.2
```

The runtime log shows:

```text
Encoder used=yes
BatchConverter used=yes
LLM=esm2_t36_3B_UR50D
input_type=seq_matrix
matrix_embedding_exists=False before ESM generation
encoder.matrix_embedding_exists=True after ESM precompute
```

## Mandatory Feature Evidence

The NPZ contains all required keys:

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
missing_mandatory_keys=[]
```

Required downstream enzyme features:

```text
M1_feature_key=embedding_pooled_vec
M1_shape=(100, 2560)
M1_dtype=float32
M1_finite_all=True
M1_nan_count=0
M1_inf_count=0
M1_std=0.2181670069694519

M2_feature_key=seq_pooled_vec
M2_shape=(100, 1024)
M2_dtype=float32
M2_finite_all=True
M2_nan_count=0
M2_inf_count=0
M2_std=0.8782537579536438

fusion_feature_key=concat_pooled_vec
fusion_shape=(100, 512)
fusion_dtype=float32
fusion_finite_all=True
fusion_nan_count=0
fusion_inf_count=0
fusion_std=0.7837310433387756
```

Optional audit features are also present:

```text
seq_matrix_max=(100,1024), float32, finite=True
seq_matrix_mean=(100,1024), float32, finite=True
embedding_matrix_max=(100,2560), float32, finite=True
embedding_matrix_mean=(100,2560), float32, finite=True
```

## UID / Manifest Evidence

```text
uids_count=100
uids_unique=100
uid_order_matches_input_manifest=True
uid_set_matches_input_manifest=True
feature_manifest_shape=(100, 11)
```

## Prob / Label Interpretation

The report correctly marks these as audit fields only:

```text
prob_shape=(100,)
prob_is_feature=no
label_shape=(100,)
label_is_feature=no
threshold=0.2
```

`Q4ZLA7` has `prob=0.99938107` and `label=1`, proving the fixed `0.2`
threshold path is active and can produce positives when present.

## Output Artifacts

```text
FEATURE_ROOT=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF2_pilot100_embeddings_20260628_191952
NPZ=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF2_pilot100_embeddings_20260628_191952/outputs/pilot100_lucapcycle_embeddings.npz
NPZ_size=4.4M
manifest=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF2_pilot100_embeddings_20260628_191952/outputs/pilot100_lucapcycle_feature_manifest.csv
audit_json=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF2_pilot100_embeddings_20260628_191952/outputs/pilot100_lucapcycle_feature_audit.json
wrapper=/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF2_pilot100_embeddings_20260628_191952/scripts/export_pilot100_embeddings.py
wrapper_sha256=1f8973732de7b9ca8132545bbbee00d357cefe54d18765c87defa15ecdb0544b
```

## Non-Blocking Archival Note

The local copy of `gateF2_pilot100_embeddings_REPORT.md` includes wrapper
critical lines and wrapper hash, but not the full wrapper source. This does not
block the computational verdict because the mandatory feature arrays, source
hashes, route evidence, threshold fix, UID checks, and audit JSON are all
present. For the full feature export gate, the return report must include the
full full-run wrapper code.

## Final Decision

```text
FEATURE_GATEF2_PILOT100_LOCAL_AUDIT_STATUS=PASS
TRAINING_USABLE_ENZYME_FEATURE_CONFIRMED=yes
FULL_FEATURE_EXPORT_ALLOWED=yes
FULL_ROUTE_MUST_BE_FEATURE_EXPORT_NOT_PREDICTION=yes
FULL_PRIMARY_FEATURE_KEY=concat_pooled_vec
FULL_KEEP_BRANCH_FEATURES=embedding_pooled_vec,seq_pooled_vec
```
