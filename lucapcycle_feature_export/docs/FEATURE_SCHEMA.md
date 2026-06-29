# Feature Schema

## Shard NPZ Files

Each shard file is named:

```text
outputs/shards/shard_000000.npz
...
outputs/shards/shard_000195.npz
```

Required arrays:

| Key | Type | Shape per regular shard | Shape final shard | Meaning |
|---|---|---:|---:|---|
| `uids` | object/string | `(1000,)` | `(743,)` | UniProt IDs in manifest order |
| `seqs` | object/string | `(1000,)` | `(743,)` | amino acid sequences |
| `prob` | numeric | `(1000,)` | `(743,)` | audit classifier probability only |
| `label` | int | `(1000,)` | `(743,)` | audit classifier label only, threshold `0.2` |
| `embedding_pooled_vec` | float32 | `(1000,2560)` | `(743,2560)` | M1 enzyme feature |
| `seq_pooled_vec` | float32 | `(1000,1024)` | `(743,1024)` | M2 enzyme feature |
| `concat_pooled_vec` | float32 | `(1000,512)` | `(743,512)` | recommended fusion feature |

## Downstream Recommendation

Default training feature:

```text
concat_pooled_vec
```

Branch features to keep:

```text
embedding_pooled_vec
seq_pooled_vec
```

Do not train on:

```text
prob
label
```

Those are model output audit fields, not enzyme features.

## Loading Example

See:

```text
scripts/load_feature_shards_example.py
```

The script shows how to read shard NPZ files and concatenate a selected feature
key. For full-scale training, prefer streaming or memory-mapped loading instead
of loading all arrays into memory at once.

