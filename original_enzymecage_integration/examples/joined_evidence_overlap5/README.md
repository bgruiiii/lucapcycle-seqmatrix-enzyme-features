# EnzymeCAGE Joined Evidence Examples

Date: 2026-06-29

This folder contains real joined evidence examples for the planned original
EnzymeCAGE + LucaPCycle feature integration.

These files show that selected reaction-enzyme rows can be joined to:

- reaction DRFP vectors;
- LucaPCycle M1 `embedding_pooled_vec`;
- LucaPCycle M2 `seq_pooled_vec`;
- LucaPCycle fusion `concat_pooled_vec`.

Files:

```text
joined_overlap5_metadata.csv
joined_overlap5_vector_preview_first8.csv
joined_overlap5_features.npz
joined_overlap5_summary.json
```

Important boundary:

```text
This folder is evidence-only. It is not a train-ready EnzymeCAGE subset.
```

It does not include all original EnzymeCAGE loader inputs such as:

- `gvp_protein_feature.pt`;
- `seq2feature.pkl`;
- `esm_node_feature.pt`;
- full molecule conformation files;
- `reacting_center.pkl` in original subset form;
- train/valid/test split configs.

The complete original-format 20-pair example is included separately under:

```text
original_enzymecage_integration/examples/enzymecage_20pair_complete/
```

That package has passed local structural validation, but full PyTorch
Geometric forward validation still requires the proper EnzymeCAGE runtime and
the patched LucaPCycle loader/model.
