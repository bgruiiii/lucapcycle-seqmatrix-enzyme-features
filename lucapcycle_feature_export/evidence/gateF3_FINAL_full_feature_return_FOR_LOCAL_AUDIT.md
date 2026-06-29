# Gate F3 Final Full Feature Return For Local Audit

Date: Mon Jun 29 09:47:23 CST 2026
Host: login09
FULL_FEATURE_ROOT: /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812

## 1. Boundary Declarations
feature_export_executed: yes, full 195743 sharded
prediction_csv_used_as_feature: no
training_executed: no
official_source_modified: no
raw_token_level_matrix_saved: no
mandatory_features: embedding_pooled_vec, seq_pooled_vec, concat_pooled_vec
M1_feature_key: embedding_pooled_vec
M2_feature_key: seq_pooled_vec
fusion_feature_key: concat_pooled_vec
recommended_downstream_feature: concat_pooled_vec

## 2. Queue State
squeue_user:
             JOBID PARTITION      NAME           USER           ST       TIME  NODES NODELIST(REASON)

## 3. Batch0 sacct
JobID|JobName|State|ExitCode|Elapsed
116150928_0|lucap_feat_b0|COMPLETED|0:0|00:22:44
116150928_0.batch|batch|COMPLETED|0:0|00:22:44
116150928_0.extern|extern|COMPLETED|0:0|00:22:44
116150928_1|lucap_feat_b0|COMPLETED|0:0|00:18:11
116150928_1.batch|batch|COMPLETED|0:0|00:18:11
116150928_1.extern|extern|COMPLETED|0:0|00:18:11
116150928_2|lucap_feat_b0|COMPLETED|0:0|00:17:03
116150928_2.batch|batch|COMPLETED|0:0|00:17:03
116150928_2.extern|extern|COMPLETED|0:0|00:17:03
116150928_3|lucap_feat_b0|COMPLETED|0:0|00:17:07
116150928_3.batch|batch|COMPLETED|0:0|00:17:07
116150928_3.extern|extern|COMPLETED|0:0|00:17:07
116150928_4|lucap_feat_b0|COMPLETED|0:0|00:18:07
116150928_4.batch|batch|COMPLETED|0:0|00:18:07
116150928_4.extern|extern|COMPLETED|0:0|00:18:07
116150928_5|lucap_feat_b0|COMPLETED|0:0|00:16:38
116150928_5.batch|batch|COMPLETED|0:0|00:16:38
116150928_5.extern|extern|COMPLETED|0:0|00:16:38
116150928_6|lucap_feat_b0|COMPLETED|0:0|00:16:57
116150928_6.batch|batch|COMPLETED|0:0|00:16:57
116150928_6.extern|extern|COMPLETED|0:0|00:16:57
116150928_7|lucap_feat_b0|COMPLETED|0:0|00:17:22
116150928_7.batch|batch|COMPLETED|0:0|00:17:22
116150928_7.extern|extern|COMPLETED|0:0|00:17:22
116150928_8|lucap_feat_b0|COMPLETED|0:0|00:16:07
116150928_8.batch|batch|COMPLETED|0:0|00:16:07
116150928_8.extern|extern|COMPLETED|0:0|00:16:08
116150928_9|lucap_feat_b0|COMPLETED|0:0|00:16:01
116150928_9.batch|batch|COMPLETED|0:0|00:16:01
116150928_9.extern|extern|COMPLETED|0:0|00:16:01
116150928_10|lucap_feat_b0|COMPLETED|0:0|00:15:35
116150928_10.batch|batch|COMPLETED|0:0|00:15:35
116150928_10.extern|extern|COMPLETED|0:0|00:15:35
116150928_11|lucap_feat_b0|COMPLETED|0:0|00:15:58
116150928_11.batch|batch|COMPLETED|0:0|00:15:58
116150928_11.extern|extern|COMPLETED|0:0|00:15:58
116150928_12|lucap_feat_b0|COMPLETED|0:0|00:15:52
116150928_12.batch|batch|COMPLETED|0:0|00:15:52
116150928_12.extern|extern|COMPLETED|0:0|00:15:52
116150928_13|lucap_feat_b0|COMPLETED|0:0|00:15:05
116150928_13.batch|batch|COMPLETED|0:0|00:15:05
116150928_13.extern|extern|COMPLETED|0:0|00:15:05
116150928_14|lucap_feat_b0|COMPLETED|0:0|00:14:40
116150928_14.batch|batch|COMPLETED|0:0|00:14:40
116150928_14.extern|extern|COMPLETED|0:0|00:14:40
116150928_15|lucap_feat_b0|COMPLETED|0:0|00:15:49
116150928_15.batch|batch|COMPLETED|0:0|00:15:49
116150928_15.extern|extern|COMPLETED|0:0|00:15:49
116150928_16|lucap_feat_b0|COMPLETED|0:0|00:13:48
116150928_16.batch|batch|COMPLETED|0:0|00:13:48
116150928_16.extern|extern|COMPLETED|0:0|00:13:48
116150928_17|lucap_feat_b0|COMPLETED|0:0|00:14:11
116150928_17.batch|batch|COMPLETED|0:0|00:14:11
116150928_17.extern|extern|COMPLETED|0:0|00:14:11
116150928_18|lucap_feat_b0|COMPLETED|0:0|00:12:56
116150928_18.batch|batch|COMPLETED|0:0|00:12:56
116150928_18.extern|extern|COMPLETED|0:0|00:12:56
116150928_19|lucap_feat_b0|COMPLETED|0:0|00:13:36
116150928_19.batch|batch|COMPLETED|0:0|00:13:36
116150928_19.extern|extern|COMPLETED|0:0|00:13:36

## 4. Worker sacct
JobID|JobName|State|ExitCode|Elapsed
116153493|lucap_feat_w00|COMPLETED|0:0|01:55:12
116153493.batch|batch|COMPLETED|0:0|01:55:12
116153493.extern|extern|COMPLETED|0:0|01:55:12
116153494|lucap_feat_w01|COMPLETED|0:0|01:54:51
116153494.batch|batch|COMPLETED|0:0|01:54:51
116153494.extern|extern|COMPLETED|0:0|01:54:51
116153495|lucap_feat_w02|COMPLETED|0:0|01:55:46
116153495.batch|batch|COMPLETED|0:0|01:55:46
116153495.extern|extern|COMPLETED|0:0|01:55:46
116153496|lucap_feat_w03|COMPLETED|0:0|01:54:09
116153496.batch|batch|COMPLETED|0:0|01:54:09
116153496.extern|extern|COMPLETED|0:0|01:54:09
116153497|lucap_feat_w04|COMPLETED|0:0|01:54:00
116153497.batch|batch|COMPLETED|0:0|01:54:00
116153497.extern|extern|COMPLETED|0:0|01:54:00
116153500|lucap_feat_w05|COMPLETED|0:0|01:54:40
116153500.batch|batch|COMPLETED|0:0|01:54:40
116153500.extern|extern|COMPLETED|0:0|01:54:40
116153503|lucap_feat_w06|COMPLETED|0:0|01:54:30
116153503.batch|batch|COMPLETED|0:0|01:54:30
116153503.extern|extern|COMPLETED|0:0|01:54:30
116153505|lucap_feat_w07|COMPLETED|0:0|01:55:21
116153505.batch|batch|COMPLETED|0:0|01:55:21
116153505.extern|extern|COMPLETED|0:0|01:55:21
116153506|lucap_feat_w08|COMPLETED|0:0|01:52:43
116153506.batch|batch|COMPLETED|0:0|01:52:43
116153506.extern|extern|COMPLETED|0:0|01:52:43
116153507|lucap_feat_w09|COMPLETED|0:0|01:52:47
116153507.batch|batch|COMPLETED|0:0|01:52:47
116153507.extern|extern|COMPLETED|0:0|01:52:47
116153509|lucap_feat_w10|COMPLETED|0:0|01:53:59
116153509.batch|batch|COMPLETED|0:0|01:53:59
116153509.extern|extern|COMPLETED|0:0|01:53:59
116153510|lucap_feat_w11|COMPLETED|0:0|01:51:38
116153510.batch|batch|COMPLETED|0:0|01:51:38
116153510.extern|extern|COMPLETED|0:0|01:51:38
116153511|lucap_feat_w12|COMPLETED|0:0|01:54:02
116153511.batch|batch|COMPLETED|0:0|01:54:02
116153511.extern|extern|COMPLETED|0:0|01:54:02
116153512|lucap_feat_w13|COMPLETED|0:0|01:52:08
116153512.batch|batch|COMPLETED|0:0|01:52:08
116153512.extern|extern|COMPLETED|0:0|01:52:08
116153516|lucap_feat_w14|COMPLETED|0:0|01:52:41
116153516.batch|batch|COMPLETED|0:0|01:52:41
116153516.extern|extern|COMPLETED|0:0|01:52:41
116153517|lucap_feat_w15|COMPLETED|0:0|01:49:23
116153517.batch|batch|COMPLETED|0:0|01:49:23
116153517.extern|extern|COMPLETED|0:0|01:49:23
116153519|lucap_feat_w16|COMPLETED|0:0|01:39:29
116153519.batch|batch|COMPLETED|0:0|01:39:29
116153519.extern|extern|COMPLETED|0:0|01:39:29
116153521|lucap_feat_w17|COMPLETED|0:0|01:38:48
116153521.batch|batch|COMPLETED|0:0|01:38:48
116153521.extern|extern|COMPLETED|0:0|01:38:48
116153524|lucap_feat_w18|COMPLETED|0:0|01:38:36
116153524.batch|batch|COMPLETED|0:0|01:38:36
116153524.extern|extern|COMPLETED|0:0|01:38:36
116153526|lucap_feat_w19|COMPLETED|0:0|01:37:50
116153526.batch|batch|COMPLETED|0:0|01:37:50
116153526.extern|extern|COMPLETED|0:0|01:37:50

## 5. Output Directory Sizes
3.3G	/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812

shard_npz_count: 196
shard_audit_json_count: 196
shard_feature_manifest_count: 196

## 6. Run Full Audit Script
# Gate F3 Full Feature Shards Audit Report

FULL_FEATURE_ROOT: /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
expected_rows: 195743
actual_total_rows: 195743
expected_shards: 196
completed_shards: 196
failed_shards: 0
missing_shards: 0

## UID Coverage
duplicate_uid_count: 0
missing_uid_count: 0
extra_uid_count: 0
uid_order_matches_full_manifest: True

## Mandatory Feature Summaries
### embedding_pooled_vec
- shapes: 196 (unique: [(1000, 2560), (743, 2560)])
- dtypes: ['float32']
- all_finite: True
- total_nan: 0
- total_inf: 0
- std_min: 0.187333
- std_max: 0.224027
- std_mean: 0.197007

### seq_pooled_vec
- shapes: 196 (unique: [(1000, 1024), (743, 1024)])
- dtypes: ['float32']
- all_finite: True
- total_nan: 0
- total_inf: 0
- std_min: 0.878254
- std_max: 0.878255
- std_mean: 0.878255

### concat_pooled_vec
- shapes: 196 (unique: [(1000, 512), (743, 512)])
- dtypes: ['float32']
- all_finite: True
- total_nan: 0
- total_inf: 0
- std_min: 0.767806
- std_max: 0.822765
- std_mean: 0.792361

## Prob/Label Audit Summaries
### prob
- shapes_count: 196
- dtypes: ['float64']
- all_finite: True
- total_nan: 0
- total_inf: 0
- global_min: 0.0000170422
- global_max: 0.9994691014

### label
- shapes_count: 196
- dtypes: ['int32']

## Status
FULL_FEATURE_SHARDS_STATUS=PASS

Report written to: /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/audits/gateF3_full_feature_shards_AUDIT.md
full_audit_report: /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/audits/gateF3_full_feature_shards_AUDIT.md

## 7. Full Audit Report Content
# Gate F3 Full Feature Shards Audit Report

FULL_FEATURE_ROOT: /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
expected_rows: 195743
actual_total_rows: 195743
expected_shards: 196
completed_shards: 196
failed_shards: 0
missing_shards: 0

## UID Coverage
duplicate_uid_count: 0
missing_uid_count: 0
extra_uid_count: 0
uid_order_matches_full_manifest: True

## Mandatory Feature Summaries
### embedding_pooled_vec
- shapes: 196 (unique: [(1000, 2560), (743, 2560)])
- dtypes: ['float32']
- all_finite: True
- total_nan: 0
- total_inf: 0
- std_min: 0.187333
- std_max: 0.224027
- std_mean: 0.197007

### seq_pooled_vec
- shapes: 196 (unique: [(1000, 1024), (743, 1024)])
- dtypes: ['float32']
- all_finite: True
- total_nan: 0
- total_inf: 0
- std_min: 0.878254
- std_max: 0.878255
- std_mean: 0.878255

### concat_pooled_vec
- shapes: 196 (unique: [(1000, 512), (743, 512)])
- dtypes: ['float32']
- all_finite: True
- total_nan: 0
- total_inf: 0
- std_min: 0.767806
- std_max: 0.822765
- std_mean: 0.792361

## Prob/Label Audit Summaries
### prob
- shapes_count: 196
- dtypes: ['float64']
- all_finite: True
- total_nan: 0
- total_inf: 0
- global_min: 0.0000170422
- global_max: 0.9994691014

### label
- shapes_count: 196
- dtypes: ['int32']

## Status
FULL_FEATURE_SHARDS_STATUS=PASS

## 8. Independent NPZ Feature Validation
expected_rows: 195743
actual_total_rows: 195743
npz_missing_shards: []
npz_failed_shards: []
uid_count: 195743
uid_unique_count: 195743
duplicate_uid_count: 0
uid_order_matches_full_manifest: True
uid_set_matches_full_manifest: True
embedding_pooled_vec_rows: 195743
embedding_pooled_vec_expected_dim: 2560
embedding_pooled_vec_dtype_expected: float32
embedding_pooled_vec_nan_count: 0
embedding_pooled_vec_inf_count: 0
embedding_pooled_vec_min: -3.5820095539093018
embedding_pooled_vec_max: 14.365099906921387
embedding_pooled_vec_mean: 0.0021445498892286577
embedding_pooled_vec_std: 0.1970369377210589
embedding_pooled_vec_bad_shape: []
seq_pooled_vec_rows: 195743
seq_pooled_vec_expected_dim: 1024
seq_pooled_vec_dtype_expected: float32
seq_pooled_vec_nan_count: 0
seq_pooled_vec_inf_count: 0
seq_pooled_vec_min: -4.8434600830078125
seq_pooled_vec_max: 5.140374660491943
seq_pooled_vec_mean: 0.0010642653299825118
seq_pooled_vec_std: 0.8782540350912273
seq_pooled_vec_bad_shape: []
concat_pooled_vec_rows: 195743
concat_pooled_vec_expected_dim: 512
concat_pooled_vec_dtype_expected: float32
concat_pooled_vec_nan_count: 0
concat_pooled_vec_inf_count: 0
concat_pooled_vec_min: -1.0
concat_pooled_vec_max: 1.0
concat_pooled_vec_mean: -0.030417524538020525
concat_pooled_vec_std: 0.7923844629315199
concat_pooled_vec_bad_shape: []
FULL_FEATURE_INDEPENDENT_VALIDATION_STATUS=PASS

## 9. Worker stderr inventory
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_00_116153493.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_01_116153494.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_02_116153495.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_03_116153496.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_04_116153497.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_05_116153500.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_06_116153503.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_07_116153505.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_08_116153506.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_09_116153507.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_10_116153509.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_11_116153510.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_12_116153511.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_13_116153512.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_14_116153516.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_15_116153517.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_16_116153519.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_17_116153521.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_18_116153524.err
size_bytes: 0
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_19_116153526.err
size_bytes: 0

## 10. Worker stdout summary tails
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_00_116153493.out
WORKER_ID: 0
SHARD shard_000020: PASS
SHARD shard_000040: PASS
SHARD shard_000060: PASS
SHARD shard_000080: PASS
SHARD shard_000100: PASS
SHARD shard_000120: PASS
SHARD shard_000140: PASS
SHARD shard_000160: PASS
SHARD shard_000180: PASS
passed_shards: 9
failed_shards: 0
WORKER_0_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_01_116153494.out
WORKER_ID: 1
SHARD shard_000021: PASS
SHARD shard_000041: PASS
SHARD shard_000061: PASS
SHARD shard_000081: PASS
SHARD shard_000101: PASS
SHARD shard_000121: PASS
SHARD shard_000141: PASS
SHARD shard_000161: PASS
SHARD shard_000181: PASS
passed_shards: 9
failed_shards: 0
WORKER_1_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_02_116153495.out
WORKER_ID: 2
SHARD shard_000022: PASS
SHARD shard_000042: PASS
SHARD shard_000062: PASS
SHARD shard_000082: PASS
SHARD shard_000102: PASS
SHARD shard_000122: PASS
SHARD shard_000142: PASS
SHARD shard_000162: PASS
SHARD shard_000182: PASS
passed_shards: 9
failed_shards: 0
WORKER_2_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_03_116153496.out
WORKER_ID: 3
SHARD shard_000023: PASS
SHARD shard_000043: PASS
SHARD shard_000063: PASS
SHARD shard_000083: PASS
SHARD shard_000103: PASS
SHARD shard_000123: PASS
SHARD shard_000143: PASS
SHARD shard_000163: PASS
SHARD shard_000183: PASS
passed_shards: 9
failed_shards: 0
WORKER_3_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_04_116153497.out
WORKER_ID: 4
SHARD shard_000024: PASS
SHARD shard_000044: PASS
SHARD shard_000064: PASS
SHARD shard_000084: PASS
SHARD shard_000104: PASS
SHARD shard_000124: PASS
SHARD shard_000144: PASS
SHARD shard_000164: PASS
SHARD shard_000184: PASS
passed_shards: 9
failed_shards: 0
WORKER_4_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_05_116153500.out
WORKER_ID: 5
SHARD shard_000025: PASS
SHARD shard_000045: PASS
SHARD shard_000065: PASS
SHARD shard_000085: PASS
SHARD shard_000105: PASS
SHARD shard_000125: PASS
SHARD shard_000145: PASS
SHARD shard_000165: PASS
SHARD shard_000185: PASS
passed_shards: 9
failed_shards: 0
WORKER_5_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_06_116153503.out
WORKER_ID: 6
SHARD shard_000026: PASS
SHARD shard_000046: PASS
SHARD shard_000066: PASS
SHARD shard_000086: PASS
SHARD shard_000106: PASS
SHARD shard_000126: PASS
SHARD shard_000146: PASS
SHARD shard_000166: PASS
SHARD shard_000186: PASS
passed_shards: 9
failed_shards: 0
WORKER_6_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_07_116153505.out
WORKER_ID: 7
SHARD shard_000027: PASS
SHARD shard_000047: PASS
SHARD shard_000067: PASS
SHARD shard_000087: PASS
SHARD shard_000107: PASS
SHARD shard_000127: PASS
SHARD shard_000147: PASS
SHARD shard_000167: PASS
SHARD shard_000187: PASS
passed_shards: 9
failed_shards: 0
WORKER_7_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_08_116153506.out
WORKER_ID: 8
SHARD shard_000028: PASS
SHARD shard_000048: PASS
SHARD shard_000068: PASS
SHARD shard_000088: PASS
SHARD shard_000108: PASS
SHARD shard_000128: PASS
SHARD shard_000148: PASS
SHARD shard_000168: PASS
SHARD shard_000188: PASS
passed_shards: 9
failed_shards: 0
WORKER_8_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_09_116153507.out
WORKER_ID: 9
SHARD shard_000029: PASS
SHARD shard_000049: PASS
SHARD shard_000069: PASS
SHARD shard_000089: PASS
SHARD shard_000109: PASS
SHARD shard_000129: PASS
SHARD shard_000149: PASS
SHARD shard_000169: PASS
SHARD shard_000189: PASS
passed_shards: 9
failed_shards: 0
WORKER_9_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_10_116153509.out
WORKER_ID: 10
SHARD shard_000030: PASS
SHARD shard_000050: PASS
SHARD shard_000070: PASS
SHARD shard_000090: PASS
SHARD shard_000110: PASS
SHARD shard_000130: PASS
SHARD shard_000150: PASS
SHARD shard_000170: PASS
SHARD shard_000190: PASS
passed_shards: 9
failed_shards: 0
WORKER_10_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_11_116153510.out
WORKER_ID: 11
SHARD shard_000031: PASS
SHARD shard_000051: PASS
SHARD shard_000071: PASS
SHARD shard_000091: PASS
SHARD shard_000111: PASS
SHARD shard_000131: PASS
SHARD shard_000151: PASS
SHARD shard_000171: PASS
SHARD shard_000191: PASS
passed_shards: 9
failed_shards: 0
WORKER_11_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_12_116153511.out
WORKER_ID: 12
SHARD shard_000032: PASS
SHARD shard_000052: PASS
SHARD shard_000072: PASS
SHARD shard_000092: PASS
SHARD shard_000112: PASS
SHARD shard_000132: PASS
SHARD shard_000152: PASS
SHARD shard_000172: PASS
SHARD shard_000192: PASS
passed_shards: 9
failed_shards: 0
WORKER_12_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_13_116153512.out
WORKER_ID: 13
SHARD shard_000033: PASS
SHARD shard_000053: PASS
SHARD shard_000073: PASS
SHARD shard_000093: PASS
SHARD shard_000113: PASS
SHARD shard_000133: PASS
SHARD shard_000153: PASS
SHARD shard_000173: PASS
SHARD shard_000193: PASS
passed_shards: 9
failed_shards: 0
WORKER_13_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_14_116153516.out
WORKER_ID: 14
SHARD shard_000034: PASS
SHARD shard_000054: PASS
SHARD shard_000074: PASS
SHARD shard_000094: PASS
SHARD shard_000114: PASS
SHARD shard_000134: PASS
SHARD shard_000154: PASS
SHARD shard_000174: PASS
SHARD shard_000194: PASS
passed_shards: 9
failed_shards: 0
WORKER_14_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_15_116153517.out
WORKER_ID: 15
SHARD shard_000035: PASS
SHARD shard_000055: PASS
SHARD shard_000075: PASS
SHARD shard_000095: PASS
SHARD shard_000115: PASS
SHARD shard_000135: PASS
SHARD shard_000155: PASS
SHARD shard_000175: PASS
SHARD shard_000195: PASS
passed_shards: 9
failed_shards: 0
WORKER_15_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_16_116153519.out
WORKER_ID: 16
SHARD shard_000036: PASS
SHARD shard_000056: PASS
SHARD shard_000076: PASS
SHARD shard_000096: PASS
SHARD shard_000116: PASS
SHARD shard_000136: PASS
SHARD shard_000156: PASS
SHARD shard_000176: PASS
passed_shards: 8
failed_shards: 0
WORKER_16_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_17_116153521.out
WORKER_ID: 17
SHARD shard_000037: PASS
SHARD shard_000057: PASS
SHARD shard_000077: PASS
SHARD shard_000097: PASS
SHARD shard_000117: PASS
SHARD shard_000137: PASS
SHARD shard_000157: PASS
SHARD shard_000177: PASS
passed_shards: 8
failed_shards: 0
WORKER_17_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_18_116153524.out
WORKER_ID: 18
SHARD shard_000038: PASS
SHARD shard_000058: PASS
SHARD shard_000078: PASS
SHARD shard_000098: PASS
SHARD shard_000118: PASS
SHARD shard_000138: PASS
SHARD shard_000158: PASS
SHARD shard_000178: PASS
passed_shards: 8
failed_shards: 0
WORKER_18_STATUS=ALL_PASS
--- /public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812/logs/gateF3_worker_19_116153526.out
WORKER_ID: 19
SHARD shard_000039: PASS
SHARD shard_000059: PASS
SHARD shard_000079: PASS
SHARD shard_000099: PASS
SHARD shard_000119: PASS
SHARD shard_000139: PASS
SHARD shard_000159: PASS
SHARD shard_000179: PASS
passed_shards: 8
failed_shards: 0
WORKER_19_STATUS=ALL_PASS

## 11. Final Required Answers
M1_feature_key: embedding_pooled_vec
M2_feature_key: seq_pooled_vec
fusion_feature_key: concat_pooled_vec
recommended_downstream_feature: concat_pooled_vec
prob_label_are_features: no
full_expected_rows: 195743
FULL_FEATURE_FINAL_RETURN_READY=yes
