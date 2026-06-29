# Joined Overlap5 Evidence Audit

Date: 2026-06-29

Folder:

```text
original_enzymecage_integration/examples/joined_evidence_overlap5/
```

Files:

| File | Meaning |
|---|---|
| `joined_overlap5_metadata.csv` | selected reaction-enzyme row metadata and join-status fields |
| `joined_overlap5_vector_preview_first8.csv` | first 8 values of DRFP and LucaPCycle M1/M2/fusion vectors |
| `joined_overlap5_features.npz` | compact real feature arrays |
| `joined_overlap5_summary.json` | source paths and shape summary |

Feature arrays expected in `joined_overlap5_features.npz`:

| Key | Shape | Dtype |
|---|---:|---|
| `drfp` | `(5, 2048)` | `float32` |
| `lucapcycle_m1` | `(5, 2560)` | `float32` |
| `lucapcycle_m2` | `(5, 1024)` | `float32` |
| `lucapcycle_concat` | `(5, 512)` | `float32` |

Boundary:

```text
This is joined evidence only. It is not a complete EnzymeCAGE train-ready
example because it does not include all original GVP / ESM / molecule /
reacting-center loader inputs.
```
