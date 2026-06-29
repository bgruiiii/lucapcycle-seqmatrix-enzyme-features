# Original EnzymeCAGE + LucaPCycle Enzyme Feature Integration Report Draft

Date: 2026-06-29

## 0. Scope Boundary

Current objective:

```text
Modify the original EnzymeCAGE training workflow so it can use the new
LucaPCycle enzyme features together with the original ESM/GVP enzyme features.
```

This report is **not** continuing the `bio_vector` / R3 retrieval training
line. That previous work is archived as a separate tool and may later be used
as an enzyme first-screening model. The current teacher-facing decision is about
the original EnzymeCAGE model line.

Boundary rule:

```text
If the final artifact type, package content, train-ready status, missing HPC
data, or an ablation boundary is unclear, stop and confirm with the user before
continuing.
```

This matters especially for examples. A joined feature preview is not the same
as a train-ready mini dataset.

No new full training run should be launched until the teacher has reviewed:

- the original EnzymeCAGE training logic;
- the current data inventory;
- the LucaPCycle feature schema;
- the proposed code-change points;
- the parameter / transfer-learning / ablation plan.

## 1. Executive Summary

Original EnzymeCAGE trains a reaction-enzyme binary classifier. For each
reaction-enzyme row, it combines reaction features and enzyme features, then
predicts whether the enzyme matches the reaction.

The original enzyme-side information includes:

- GVP structure/pocket graph features;
- ESM node features for pocket residues;
- ESM sequence-level mean feature.

Our new enzyme-side information is from LucaPCycle:

- M1: `embedding_pooled_vec`, shape `(N, 2560)`;
- M2: `seq_pooled_vec`, shape `(N, 1024)`;
- fusion: `concat_pooled_vec`, shape `(N, 512)`.

My technical recommendation is to propose `concat_pooled_vec` as the first
primary added feature because it is already the fused LucaPCycle representation
and has the smallest dimensionality. However, M1 and M2 should be kept for
ablation. The final choice should be made by the teacher.

I do **not** recommend blindly running the full dataset with the old parameters.
The safer plan is:

1. audit UID join coverage between original EnzymeCAGE training UIDs and the
   full LucaPCycle feature shards;
2. implement a small original-EnzymeCAGE-compatible LucaPCycle feature loader;
3. run smoke / pilot experiments;
4. compare from-scratch training and partial checkpoint initialization;
5. run teacher-approved ablations before any full-scale final run.

## 2. Original EnzymeCAGE Training Logic

This section is written for teacher review of the original training line before
we add LucaPCycle features. The key point is that original EnzymeCAGE is not a
simple "ESM vector + reaction vector" classifier. Its default model combines:

- protein GVP structure/pocket graph features;
- ESM-C pocket-node features aligned to the GVP nodes;
- ESM-C sequence-level mean features;
- DRFP reaction fingerprints;
- SchNet substrate/product molecular graphs;
- reaction-center-aware attention between enzyme pocket and reaction atoms.

### 2.1 Complete Code Appendix

The complete original training code needed for inspection has been copied
without shortening into:

```text
custom/docs/enzyme_feature_expansion/enzymecage_original_training_code_appendix_20260629
```

The appendix is intended to be included in the final GitHub package so the
teacher can download the package and read the exact training implementation.

Appendix inventory:

| Appendix file | Source role | Lines | SHA256 |
|---|---|---:|---|
| `root/train.py` | main original EnzymeCAGE training entry | 226 | `60342830e248c57c0e879bff114b3d636fb50431cc0507a2381f1632be99f9b4` |
| `root/train_enzyme_encoder.py` | separate ESM-C enzyme encoder training script | 303 | `9a6c2c77d89ba4a48c0d1cb14c086267a60b51a22a50af7da9ca594c5aea62b4` |
| `root/config.py` | YAML config loader | 10 | `6c8f8ac2fb3061a5ec63bb8212b1551027adcdafd049bc61b0bde2d4049a03de` |
| `enzymecage/model.py` | EnzymeCAGE model definition | 328 | `e7a765b79353ad01fbd19bfa798acafd8558806f3f666df6f4e2fa1ae1e305bd` |
| `enzymecage/base.py` | evaluation metric logic | 70 | `abdfe7875a2b0c49032031dbc54915c435ed0bda895e0cce14c92be0be7421de` |
| `enzymecage/baseline.py` | baseline ESM+DRFP classifier | 47 | `a8a3b7abaf347e7089e87b1a89d0ca94bdffb10fa4fc4a5ec9901e1f3dcb961b` |
| `dataset/geometric.py` | main geometric dataset loader | 401 | `caafea4b3f9618de459a913f628cc1c5aae153f84dc46f18914e722d40c099c6` |
| `dataset/baseline.py` | baseline dataset loader | 80 | `0ebd354b5ba05c0d8ee9f6c23c03d88b4a81ad3b8657e5b15b70e38a05b62806` |
| `dataset/sharded_protein.py` | sharded protein feature loader | 83 | `4e863b3152401838440320209cb854b2577d3b15529b54decbe065fda9d5d369` |
| `gvp/gvp_dataset.py` | older GVP dataset utilities | 296 | `35a6a078d31592e91af35fb144ef4b9409617650b9c3e2ecfa710edf9d5e8b05` |
| `config_train_pretrain/seed_42.yaml` | original pretrain config | 32 | `9e3745055c50301ce7dc5b192f3d21be6ff38156e90a0a7e004193a5af0514fa` |
| `config_demo/train.yaml` | toy/demo config | 32 | `8171c1316182f1ea45253c088f739df42b77ab8e960f72e7f88fd9446878f7ce` |

### 2.2 How Original Training Is Launched

Default launch command:

```bash
python train.py --config config/train/pretrain/seed_42.yaml
```

Execution sequence in `train.py`:

1. `argparse` requires `--config`.
2. `Config` loads the YAML and exposes each key as an attribute.
3. `check_files(model_conf)` asserts that configured input paths exist.
4. `seed_everything(seed)` fixes Python, NumPy, PyTorch, CUDA seeds, sets
   `torch.set_num_threads(5)`, and disables CuDNN benchmarking.
5. `backup_config(args.config)` writes a copy of the YAML to
   `ckpt_dir/config.yaml`.
6. `main(model_conf)` constructs the model, dataset, dataloaders, optimizer,
   scheduler, loss, training loop, validation/test evaluation, and outputs.

Important default parameters from `config/train/pretrain/seed_42.yaml`:

| Parameter | Value |
|---|---:|
| `model` | `EnzymeCAGE` |
| `interaction_method` | `geo-enhanced-interaction` |
| `rxn_inner_interaction` | `True` |
| `pocket_inner_interaction` | `True` |
| `use_prods_info` | `False` |
| `use_structure` | `True` |
| `use_drfp` | `True` |
| `use_esm` | `True` |
| `esm_model` | `ESM-C_600M` |
| `seed` | `42` |
| `num_epochs` | `20` |
| `lr_init` | `0.0003` |
| `batch_size` | `256` |
| `use_gradient_accumulation` | `False`, but the flag is not used in the loop |
| `weight_col` | `null` |
| `label_column_name` | `Label`, but the loader directly reads `Label` |
| `optimizer` | Adam over all model parameters |
| `scheduler` | `LambdaLR`, factor `0.95 ** epoch` after each epoch |
| best checkpoint metric | validation `AUC` |

Note: although the YAML has a `model` key, this `train.py` does not branch on
that key. It directly constructs `EnzymeCAGE` and directly calls
`create_geometric_dataset`. The imported `Baseline` and `create_baseline_dataset`
are not used in this training entry.

Original configured input paths:

| Config key | Original default path | Required by |
|---|---|---|
| `train_path` | `dataset/training/train.csv` | split CSV |
| `valid_path` | `dataset/training/valid.csv` | split CSV |
| `test_path` | `dataset/training/valid.csv` | split CSV; same as valid in this config |
| `rxn_fp` | `dataset/RHEA/2025-02-05/feature/reaction/drfp/rxn2fp.pkl` | reaction DRFP dict |
| `protein_gvp_feat` | `dataset/RHEA/2025-02-05/feature/protein/gvp_feature/gvp_protein_feature.pt` | protein GVP graph features |
| `esm_mean_feature` | `dataset/RHEA/2025-02-05/feature/protein/ESM-C_600M/protein_level/seq2feature.pkl` | sequence-level ESM features |
| `esm_node_feature` | `dataset/RHEA/2025-02-05/feature/protein/ESM-C_600M/pocket_node_feature/esm_node_feature.pt` | pocket-node ESM features |
| `mol_conformation` | `dataset/RHEA/2025-02-05/feature/reaction/molecule_conformation` | `mol2id.csv`, SDF files, optional mol graph cache |
| `reaction_center` | `dataset/RHEA/2025-02-05/feature/reaction/reacting_center/reacting_center.pkl` | atom-level reacting-center map |
| `ckpt_dir` | `checkpoints/pretrain/seed_42` | output directory |
| `pretrain_model` | `null` | optional checkpoint to load before training |

### 2.3 Input Tables And Feature Files

The split CSVs must contain at least these columns:

| Column | Used as | Code location |
|---|---|---|
| `UniprotID` | enzyme UID / protein feature key | `enzymecage/base.py` constants and `geometric.py` |
| `CANO_RXN_SMILES` | reaction key / reaction string | `geometric.py` |
| `sequence` | sequence key for ESM mean lookup | `geometric.py` |
| `Label` | binary target | `geometric.py` |
| optional `weight_col` | sample weight for training loss only | `train.py` and `geometric.py` |

Feature file expectations:

| File | Expected structure in code | Join key |
|---|---|---|
| `rxn2fp.pkl` | pickle dict, value is 2048-dim reaction fingerprint | `CANO_RXN_SMILES` |
| `gvp_protein_feature.pt` | dict or sharded mapping; each UID maps to protein coordinates, sequence, scalar/vector node features, edge features | `UniprotID` |
| `esm_node_feature.pt` | dict or sharded mapping; each UID maps to pocket-node ESM array `[n_pocket_nodes, esm_dim]` | `UniprotID` |
| `seq2feature.pkl` | pickle dict; each sequence maps to sequence-level ESM vector | `sequence`, not UID |
| `mol_conformation/mol2id.csv` | table mapping molecule SMILES to SDF file ID | molecule SMILES after splitting the reaction |
| `mol_conformation/*.sdf` | 3D conformer files loaded by RDKit | ID from `mol2id.csv` |
| `mol_conformation/mol_graph_dict.pt` | optional cache generated from SDFs | molecule SMILES |
| `reacting_center.pkl` | dict mapping reaction to substrate/product reacting atom indices | `CANO_RXN_SMILES` |

`enzymecage/dataset/sharded_protein.py` supports both ordinary `torch.load`
objects and lightweight marker dicts for sharded feature stores. For sharded
protein features it recognizes `__format__ == "sharded_gvp_v1"`. For sharded
pocket-node ESM features it recognizes `__format__ == "sharded_esm_pocket_v1"`.

### 2.4 Dataset Construction And Filtering

Dataset creation is done by:

```python
create_geometric_dataset(
    train_path=model_conf.train_path,
    valid_path=model_conf.valid_path,
    test_path=model_conf.test_path,
    protein_gvp_feat=model_conf.protein_gvp_feat,
    rxn_fp_path=model_conf.rxn_fp,
    mol_sdf_dir=model_conf.mol_conformation,
    esm_node_feature_path=model_conf.esm_node_feature,
    esm_mean_feature_path=model_conf.esm_mean_feature,
    reaction_center_path=model_conf.reaction_center,
    weight_col=weight_col,
)
```

The construction order is:

1. Load all protein GVP features once.
2. Load all pocket-node ESM features once.
3. Build train, valid, and test `GeometricDataset` objects.
4. For each split, filter rows to the intersection of:
   - UIDs present in the split CSV;
   - UIDs present in the GVP feature mapping;
   - UIDs present in the pocket-node ESM feature mapping.

This filtering is important:

```text
df_data = df_data[df_data[UniprotID].isin(intersect_proteins)]
```

The loader prints the post-filter split size but does not fail if many rows are
removed. It also does not pre-filter by reaction DRFP coverage, molecule SDF
coverage, reacting-center coverage, or sequence-level ESM mean coverage. Those
problems appear later during item loading or are hidden by a zero-vector fallback.

For each retained row, `GeometricDataset.get(idx)` creates one PyTorch
Geometric `HeteroData` object:

| Field | Meaning | Shape / content |
|---|---|---|
| `data.y` | binary label | scalar float |
| `data.rxn` | reaction string | `CANO_RXN_SMILES` |
| `data.uid` | enzyme ID | `UniprotID` |
| `data.seq` | protein sequence from GVP feature | string |
| `data.node_xyz` | protein pocket coordinates | `[n_nodes, 3]` |
| `data.reaction_feature` | DRFP reaction feature | `[2048]` |
| `data.esm_feature` | sequence-level ESM feature | `[esm_dim]`, or zeros if missing |
| `data.weight` | row weight | scalar float |
| `data['protein'].node_s` | GVP scalar node feature | original GVP feature |
| `data['protein'].node_v` | GVP vector node feature | original GVP feature |
| `data['protein', 'p2p', 'protein'].edge_index` | protein graph edges | GVP edge index |
| `data['protein', 'p2p', 'protein'].edge_s` | GVP scalar edge feature | original GVP feature |
| `data['protein', 'p2p', 'protein'].edge_v` | GVP vector edge feature | original GVP feature |
| `data['protein'].esm_node_feature` | ESM-C pocket-node feature | `[n_nodes, esm_dim]` |
| `data['substrates'].*` | substrate atom graph | merged molecular graph |
| `data['products'].*` | product atom graph | merged molecular graph |
| `data['substrates'].reacting_center` | substrate atom mask | one value per substrate atom |
| `data['products'].reacting_center` | product atom mask | one value per product atom |

The code asserts that the number of GVP protein nodes equals the number of
pocket-node ESM rows:

```text
len(data['protein'].esm_node_feature) == len(protein_node_xyz)
```

The dataloaders use:

```python
follow_batch = [
    "protein",
    "reaction_feature",
    "esm_feature",
    "substrates",
    "products",
]
```

This is not just cosmetic. `reaction_feature` and `esm_feature` are row-level
vectors, and `follow_batch` creates `reaction_feature_batch` and
`esm_feature_batch`, which the model later uses with `to_dense_batch`. If we add
a row-level LucaPCycle vector in the same style, it must also be added to
`follow_batch` or handled with a different batching path.

Dataloader settings:

| Split | Shuffle | `drop_last` | Batch size |
|---|---:|---:|---:|
| train | `True` | `True` | YAML `batch_size`, default 256 |
| valid | `False` | `False` | YAML `batch_size`, default 256 |
| test | `False` | `False` | YAML `batch_size`, default 256 |

### 2.5 Model Forward Logic

The core model is `enzymecage/model.py::EnzymeCAGE`.

Model initialization sets:

| Internal value | Default meaning |
|---|---|
| `embed_dim = 128` | molecule/GVP hidden size |
| `attention_output_dim = 128` | enzyme-compound interaction output unit |
| `pair_repr_dim = 32` | pair representation dimension |
| `dis_onehot_class = 16` | protein distance bin one-hot classes |
| `esm_dim = 1152` | when `esm_model == "ESM-C_600M"` |
| `sigmoid_readout = False` | MLP returns logits; sigmoid is applied for metrics |

The default forward path has three final feature streams.

#### 2.5.1 Structure / Pocket Interaction Stream

This stream runs when `use_structure=True`.

Steps:

1. Read GVP scalar/vector protein node and edge features from
   `data['protein']`.
2. Run the GVP encoder:
   `gvp_output = self.gvp_encoder(nodes, edge_index, edges)`.
3. Read pocket-node ESM features:
   `esm_output = data['protein'].esm_node_feature`.
4. Concatenate GVP and pocket-node ESM at node level:
   `enzyme_output = torch.cat([gvp_output, esm_output], dim=-1)`.
5. Convert protein nodes to dense batches with `to_dense_batch`.
6. Encode substrate and product molecular graphs with SchNet.
7. Convert substrate/product atom representations to dense batches.
8. If `interaction_method == "geo-enhanced-interaction"`:
   - calculate protein distance pairs from `data.node_xyz`;
   - use distance-derived attention bias if `pocket_inner_interaction=True`;
   - run enzyme self-attention;
   - read substrate/product reacting-center masks;
   - run substrate-product cross attention if `rxn_inner_interaction=True`;
   - calculate enzyme-substrate interaction weights;
   - run `EnzymeCompoundCrossAttention`.
9. Append the resulting `infomation_fused` tensor to `all_features`.

Important: the structure stream is not pure GVP in the original code. It is
GVP plus pocket-node ESM before attention. Therefore a strict `GVP-only`
ablation cannot be produced by just setting `use_esm=False`, because that flag
only controls the later sequence-level ESM stream.

With the default config:

```text
GVP output dimension per pocket node: 128
ESM-C pocket-node dimension: 1152
concatenated enzyme node dimension: 1280
enzyme attention embed dimension: 512
final structure interaction dimension when use_prods_info=False: 256
```

#### 2.5.2 Sequence-Level ESM Stream

This stream runs when `use_esm=True`.

The loader stores `data.esm_feature` as a row-level vector. During batching,
PyG concatenates these row vectors and creates `data.esm_feature_batch` because
`esm_feature` is in `follow_batch`. The model restores `[batch, esm_dim]` by:

```python
esm_embedding, _ = to_dense_batch(data.esm_feature, data.esm_feature_batch)
all_features.append(esm_embedding)
```

For ESM-C 600M this contributes `1152` dimensions to the final MLP input.

#### 2.5.3 DRFP Reaction Stream

This stream runs when `use_drfp=True`.

It uses the same row-level batching pattern:

```python
reaction_feature, _ = to_dense_batch(
    data.reaction_feature,
    data.reaction_feature_batch,
)
all_features.append(reaction_feature)
```

This contributes `2048` dimensions to the final MLP input.

#### 2.5.4 Final Concatenation And MLP

The model concatenates all enabled streams:

```python
all_features = torch.cat(all_features, dim=-1)
output = self.mlp(all_features).squeeze(-1)
```

With the default config:

```text
structure interaction features: 256
ESM-C sequence mean features: 1152
DRFP reaction features: 2048
total MLP input: 3456
```

The default MLP becomes:

```text
BatchNorm1d(3456)
Dropout(0.2)
Linear(3456 -> 2048)
LeakyReLU
BatchNorm1d(2048)
Dropout(0.2)
Linear(2048 -> 1024)
LeakyReLU
BatchNorm1d(1024)
Dropout(0.2)
Linear(1024 -> 1)
```

Since `sigmoid_readout=False`, the training loss receives raw logits. Sigmoid
is applied only for prediction/metric calculation.

### 2.6 Loss, Optimizer, Scheduler, And Training Loop

Loss:

```python
loss_func = nn.BCEWithLogitsLoss(reduction="none")
```

The helper `calculate_loss` then applies row weights:

```python
weighted_loss = loss_func(pred, target) * weight
return torch.mean(weighted_loss)
```

If `weight_col` is `null`, every row receives weight `1`. If `weight_col` is
provided, only the training dataset receives that column as weights; validation
and test datasets are constructed without the weight column.

Training loop per epoch:

1. Set `model.train()`.
2. Iterate over `train_loader`.
3. Attach `batch.epoch = epoch`.
4. Move batch to GPU/CPU device.
5. Run `pred = model(batch)`.
6. Calculate weighted BCE-with-logits loss.
7. Run `loss.backward()`.
8. Run `optimizer.step()`.
9. Run `optimizer.zero_grad()`.
10. Collect predictions, targets, and reaction strings for train metrics.
11. Save `epoch_%d.pth`.
12. Calculate train metrics.
13. Evaluate valid and test loaders.
14. Save best model if validation AUC improves.
15. Step the scheduler once.

Optimizer and scheduler:

| Item | Original behavior |
|---|---|
| optimizer | `torch.optim.Adam(model.parameters(), lr=lr_init)` |
| initial LR | `0.0003` in seed_42 config |
| scheduler | `torch.optim.lr_scheduler.LambdaLR` |
| decay | `0.95 ** epoch` |
| scheduler step | once after each epoch |
| gradient accumulation | function exists, YAML flag exists, but the training loop steps every batch |
| mixed precision | not used |
| gradient clipping | not used |

### 2.7 Metric Logic

Metric calculation is implemented in `enzymecage/base.py::BaseModel`.

For evaluation:

1. `model.evaluate(dataloader)` runs forward on every batch.
2. If the model returns logits, sigmoid is applied.
3. `calc_metric(pred, target, rxns)` computes metrics.

Reported metrics:

| Metric | Implementation detail |
|---|---|
| `Accuracy` | `accuracy_score(target, np.rint(preds))` |
| `AUC` | if reaction strings are passed, compute AUC within each reaction group, skip reaction groups with only one class, then average |
| `Precision` | threshold by `np.rint(preds)` |
| `Recall` | threshold by `np.rint(preds)` |
| `F1` | threshold by `np.rint(preds)` |

This means the reported AUC is not simply one global row-level AUC. It is closer
to a per-reaction ranking metric averaged across reactions. For enzyme
retrieval, this design is meaningful because it asks whether true enzymes rank
higher than negative enzymes for the same reaction.

Important edge case: if every reaction group has only one class, the AUC list
can become empty and the mean can become `nan`. This is especially relevant for
very small pilot subsets.

### 2.8 Checkpoint And Output Logic

Output directory:

```text
ckpt_dir from config, default checkpoints/pretrain/seed_42
```

Files written:

| File | When written | Meaning |
|---|---|---|
| `config.yaml` | before training | backup of the exact YAML |
| `epoch_0.pth`, `epoch_1.pth`, ... | every epoch | full model `state_dict` after that training epoch |
| `best_model.pth` | when validation AUC is greater than previous best | best validation-AUC checkpoint |
| `best_model_metrics_valid.json` | with best model | validation metrics at best epoch |
| `best_model_metrics_test.json` | with best model | test metrics at same epoch |
| `test_result.csv` | after reloading best model | test split rows plus `pred` |
| `valid_result.csv` | after reloading best model | valid split rows plus `pred` |

Best model selection:

```text
best_metric starts at 0.
If valid_metric["AUC"] > best_metric, save best_model.pth.
```

After all epochs, the script reloads `best_model.pth` and re-evaluates test and
valid splits. Therefore, if validation AUC is never greater than `0` or becomes
`nan` throughout a pilot run, `best_model.pth` may never be created and the
final reload will fail.

Pretrained model loading:

```python
pretrain_model = torch.load(model_conf.pretrain_model, map_location=device)
model.load_state_dict(pretrain_model)
```

This is strict loading. If LucaPCycle changes the MLP input dimension or adds new
modules, this original loading logic will fail unless we implement partial
checkpoint loading and explicitly report missing/unexpected/incompatible keys.

### 2.9 Code-Based Pitfalls And Modification Risks

This section records implementation details that are easy to miss if we only
read config names. It should be treated as a pre-implementation audit: before
we tell the teacher that an experiment is easy, we must check whether the
original code path actually supports it.

| Risk / pitfall | Code evidence | Affected change or experiment | Failure mode | Required mitigation / teacher decision |
|---|---|---|---|---|
| Strict `GVP-only` is not config-only | `model.py:238-245` runs the GVP encoder and then concatenates `gvp_output` with `data['protein'].esm_node_feature` inside the structure branch | GVP-only ablation | Setting `use_esm=False` still leaves pocket-node ESM inside the structure stream, so the result is not pure GVP | Add an explicit `use_pocket_esm` or `structure_node_feature_mode` option; teacher should decide whether "GVP-only" means removing pocket ESM or keeping original structure stream |
| `use_esm=False` only removes sequence-level ESM mean | `model.py:299-301` only guards appending `data.esm_feature`; the pocket-node ESM path at `model.py:244-245` is independent | GVP-only, ESM-off, and combined ablations | Ablation labels become misleading if sequence-level ESM and pocket-node ESM are not separated | Report enzyme ESM as two sources: sequence-level ESM and pocket-node ESM; expose separate switches if teacher wants strict ablations |
| `ESM-only` is not one single existing path | Root `train.py:68-78` always constructs `EnzymeCAGE`; baseline code exists in `enzymecage/baseline.py:11-35`, but root training does not select it | ESM-only ablation | "ESM-only" could mean EnzymeCAGE with `use_structure=False,use_drfp=False,use_esm=True`, or the separate `Baseline` architecture with ESM+DRFP | Teacher should approve the exact ESM-only definition; if using `Baseline`, root `train.py` needs a model/dataset branch |
| YAML `model` is not honored by root training | `config/train/pretrain/seed_42.yaml:1` says `model: EnzymeCAGE`, but `train.py:68-78` directly constructs `EnzymeCAGE`; `Baseline` imports at `train.py:16-17` are unused | Baseline, Luca-only, or alternative model tests | Changing YAML `model` will not switch the training code | Add an explicit model factory/branch or document that root training is EnzymeCAGE-only |
| Turning off model feature flags does not remove dataset requirements | `train.py:93-102` always calls `create_geometric_dataset` with GVP, pocket-node ESM, DRFP, SDF, ESM mean, and reacting-center paths | ESM-only, DRFP-only, Luca-only, small examples | Even if the model will not use structure, the dataset can still require structure, molecule, and reaction-center files | For strict lightweight ablations, add a lighter dataset path or make `GeometricDataset` conditional; otherwise every "train-ready" example must include all original assets |
| The loader filters only by GVP and pocket-node ESM UID intersection | `geometric.py:368-371` filters split rows to UIDs in both `protein_gvp_feat` and `esm_node_feature`, then only prints final size | Full run and pilot data coverage | Large row loss can happen silently before training; missing LucaPCycle coverage is not checked yet | Add a preflight coverage report for CSV UIDs vs GVP, pocket ESM, ESM mean, DRFP, molecule, reaction-center, and LucaPCycle UIDs |
| Original ESM mean joins by sequence, not UID | `geometric.py:350-356` checks whether `self.seqs[idx]` exists in `self.esm_feat_dict` | Joining LucaPCycle and original ESM features | LucaPCycle is UID-keyed while sequence-level ESM is sequence-keyed; duplicate/changed sequences can complicate audits | Coverage reports must include both UID-based and sequence-based joins |
| Missing ESM mean becomes a zero vector | `geometric.py:350-356` prints `ESM feature not found` and returns `torch.zeros(self.esm_dim)` | Any experiment using sequence-level ESM | Missing ESM coverage can be hidden as real zeros; model may train with unintended feature blanks | For teacher-facing runs, count missing ESM rows before training and optionally fail fast above a threshold |
| GVP nodes and pocket-node ESM rows must match exactly | `geometric.py:334-340` asserts `n_nodes_esm == n_nodes_gvp` | Train-ready examples and full HPC data | A subset built from mismatched sources will crash at item loading | Any example package must preserve paired GVP and pocket-node ESM generated from the same UID/pocket processing |
| Molecule graph loading can hide earlier missing SDFs | `geometric.py:203-215` catches SDF errors and continues; `geometric.py:255-263` catches molecule lookup errors but still proceeds to merge lists | Small train-ready subset, full run with incomplete molecule conformation | A missing molecule may produce confusing downstream errors such as undefined `substrate_data_list` or failed merge | Preflight every molecule in split reactions against `mol2id.csv`, SDF files, and `mol_graph_dict.pt` before training |
| `reaction_center` is effectively required in the current path | `_generate_reacting_center` calls `self.reacting_center_map.get(...)` at `geometric.py:283`; the exception path calls undefined `sss` at `geometric.py:294` | Train-ready examples, reaction-center ablation | Omitting `reaction_center.pkl` can intentionally or accidentally crash the loader | Keep reacting-center files in examples and full runs unless code is patched to create all-zero centers cleanly |
| Row-level vector batching depends on `follow_batch` | `train.py:64` lists `reaction_feature` and `esm_feature`; `model.py:299-305` consumes `esm_feature_batch` and `reaction_feature_batch` | LucaPCycle feature insertion | Adding `data.lucapcycle_feature` without adding batching support will make `to_dense_batch` impossible or require a different forward path | Add `lucapcycle_feature` to `follow_batch`, or store the feature in an already batched shape and document that design |
| Final MLP input dimension is coupled to enabled streams | `model.py:156-174` calculates `in_feat_dim`; `model.py:202-223` rewrites `hidden_dims[0]` and builds the MLP | Adding M1, M2, or fusion vectors | If LucaPCycle is appended, `BatchNorm1d` and the first `Linear` layer dimensions change | Update `in_feat_dim`, add a Luca projection if desired, and define checkpoint compatibility rules |
| Strict checkpoint loading will fail after shape changes | `train.py:80-83` calls `model.load_state_dict(pretrain_model)` strictly | Transfer learning from original EnzymeCAGE | New Luca modules are missing and the first MLP layer shape may differ; plain loading fails. Even `strict=False` does not solve same-key shape mismatches | Implement same-shape compatible loading: filter checkpoint keys by name and tensor shape, then report loaded / skipped / missing keys |
| Inference must be patched together with training | `infer.py:38-65` mirrors the EnzymeCAGE model/dataset path and `infer.py:98-100` strictly loads checkpoints | Any trained LucaPCycle-augmented model | A model trained with LucaPCycle cannot be used by original inference because the inference dataset/model lacks Luca fields and dimensions | Patch `infer.py` in the same release or explicitly mark inference as pending |
| `use_gradient_accumulation` is present but inactive | YAML has `use_gradient_accumulation: False`; `train.py:25-30` defines `get_accumulation_steps`, but `train.py:135-137` steps optimizer every batch | Memory-constrained full training | We cannot reduce batch size and claim effective batch 256 unless the loop is changed | If teacher wants accumulation, implement it explicitly and log effective batch size |
| Train loader drops the final partial batch | `train.py:106` uses `drop_last=True` for the train loader | Small smoke tests and pilots | A small pilot may silently train on fewer rows, or zero batches if the split is smaller than batch size | Use smaller batch size or set `drop_last=False` for tiny smoke tests; report rows and batches actually used |
| Best checkpoint may never be written | `train.py:117` sets `best_metric = 0`; `train.py:171-179` saves only if validation AUC is greater than 0; `train.py:190` always reloads `best_model.pth` | Small pilots and one-class validation splits | If AUC is `nan`, `-1`, or never greater than 0, final reload fails | Initialize best metric as `-inf`, handle `nan`, and save a fallback final checkpoint for smoke runs |
| Per-reaction AUC can become `nan` | `base.py:49-58` skips one-class reaction groups and averages the remaining `auc_list` | Small validation subsets | If every reaction group is one-class, `np.mean([])` returns `nan` | Pilot splits must include at least one positive and one negative for each evaluated reaction, or metric code must fall back to global AUC |
| Original `test_path` is actually validation in default config | `config/train/pretrain/seed_42.yaml:20-22` sets `test_path` to `dataset/training/valid.csv` | Reporting final model quality | The reported "test" metric is not an independent test metric unless the config is changed | Teacher should approve split files before final claims |
| `label_column_name` exists but the loader reads literal `Label` | YAML has `label_column_name: Label`; `geometric.py:170` and `dataset/baseline.py:29` directly read `self.df_data['Label']` | Reusing tables with different label column names | Changing `label_column_name` in YAML will not work | Either keep `Label` in all split CSVs or patch datasets to honor the config |
| Mutable default `hidden_dims` can leak across instances | `model.py:129` and `baseline.py:12` use list defaults, then mutate `hidden_dims[0]` | Multiple model constructions in one Python process, tests, or sweeps | A later model instance may inherit a changed first dimension unexpectedly | Replace list defaults with `None` and create a fresh list inside constructors when patching |
| Current `check_files` does not know LucaPCycle paths | `utils.py:11-31` validates only original config keys | LucaPCycle-enabled config | A missing Luca feature root may not fail until dataset loading or forward pass | Add `lucapcycle_feature_root` / `lucapcycle_feature_path` validation to `check_files` |

Implication for proposed experiments:

```text
Every experiment should be labeled as one of:
1. config-only under the current code;
2. small code change;
3. loader/model change;
4. blocked until HPC data is returned.
```

For the current LucaPCycle integration, the honest classification is:

| Experiment or change | Current support level | Notes |
|---|---|---|
| Original full EnzymeCAGE with GVP + pocket ESM + sequence ESM + DRFP | config/code already support it if all original assets exist | Requires full original GVP/ESM/molecule/reaction files |
| Sequence-level ESM off, original structure stream kept | config-only | Set `use_esm=False`, but this is not strict ESM-free because pocket-node ESM remains inside structure |
| Strict GVP-only | small model code change plus dataset coverage audit | Need to remove/bypass pocket-node ESM in the structure branch |
| Strict sequence-ESM-only | loader/training branch decision required | Could use geometric path with structure/DRFP off, but dataset still requires geometric files unless patched |
| Baseline ESM+DRFP | code exists, but root `train.py` does not select it | Need training branch or separate script |
| LucaPCycle appended to original EnzymeCAGE | loader/model/train/infer change | Recommended first implementation path after teacher approval |
| LucaPCycle-only | larger loader/model branch | Need decide whether reaction DRFP remains; if no structure, current geometric loader is unnecessarily heavy |
| Transfer learning after adding LucaPCycle | checkpoint loading change | Need same-shape partial loading and clear loaded/skipped-key report |

## 3. Current Data Inventory

This section separates three different things that are easy to mix together:

1. **Original EnzymeCAGE-required inputs**: the exact `pt` / `pkl` / SDF /
   CSV-style inputs that `train.py` and `create_geometric_dataset` expect.
2. **Our clean local intermediate package**: useful, real project data with
   reaction/enzyme/microbe tables and feature metadata, but not by itself the
   exact original-EnzymeCAGE training directory.
3. **LucaPCycle enzyme features**: the new M1/M2/fusion features that should be
   joined to original EnzymeCAGE by UniProt ID.

The current report is about enzyme feature integration. Microbe-related files
are recorded for completeness and later degradation-microbe retrieval, but they
are not used in the current original-EnzymeCAGE enzyme model modification.

### 3.1 Local Asset Summary

| Data package | Path | Observed size | Observed status |
|---|---|---:|---|
| clean local intermediate package | `custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01` | `1.3G` | present; useful for counts, metadata, reaction features, and examples; not exact original-EnzymeCAGE loader format by itself |
| microbe long-preference add-on directory | `custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01_MICROBE_LONG_PREF_ADDON` | `697M` | present; later microbe/path preference work, not current enzyme model input |
| microbe long-preference add-on archive | `custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01_MICROBE_LONG_PREF_ADDON.tar.gz` | `34M` | present; compressed add-on |
| 300-example package | `custom/github_upload/reaction_enzyme_microbe_300_examples_2026-06-01` | `452M` | present; useful for example extraction/conversion; not yet original-loader train-ready |
| 300-example ESM-C zip | `custom/github_upload/reaction_enzyme_microbe_300_examples_2026-06-01_FULL_WITH_ESMC.zip` | `436M` | present; `1744` ZIP entries; useful for examples |
| LucaPCycle sample20 NPZ | `custom/docs/bio_vector/sample20_lucapcycle_embeddings.npz` | `896K` | present; real LucaPCycle feature sample |
| LucaPCycle sample20 manifest | `custom/docs/bio_vector/sample20_lucapcycle_feature_manifest.csv` | `8.0K` | present; `20` rows, `11` columns |
| LucaPCycle delivery package | `custom/docs/enzyme_feature_expansion/lucapcycle_seq_matrix_feature_delivery_package_20260629` | `1020K` | present; schema/docs/sample package |

### 3.2 Clean Local Intermediate Package

Path:

```text
custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01
```

Audited local size: `1.3G`.

Audited counts and shapes:

| File | Rows / shape | Notes |
|---|---:|---|
| `tables/reaction_enzyme_pairs.csv` | `145607` rows, `37` columns | main reaction-enzyme table; has `example_id`, `RHEA_ID`, `UniprotID`, `CANO_RXN_SMILES`, `sequence`, organism fields, etc. |
| `tables/examples_index.csv` | `145607` rows, `8` columns | compact row index / organism metadata |
| `features/enzyme/pocket_info.csv` | `107731` rows, `3` columns | unique UID pocket metadata |
| `features/enzyme/esm_c_feature_status.csv` | `107731` rows, `5` columns | ESM-C availability/status metadata |
| `features/enzyme/gvp_sharded_pool/selected_training_uids.csv` | `107731` rows | selected training UID list |
| `features/enzyme/pocket_pdb/selected_pocket_pdb_manifest.csv` | `107731` rows | selected pocket PDB manifest |
| `features/reaction/reaction_feature_metadata.jsonl` | `145607` rows | reaction feature metadata |
| `features/reaction/reaction_features.npz::drfp` | `(145607, 2048)`, float32 | row-level DRFP |
| `features/reaction/molecules.csv` | `624342` rows, plus header | molecule rows used by examples |
| `features/reaction/molecule_conformation/*.sdf` | `4272` local SDF files | example/clean package molecule conformations |
| `features/microbe/microbe_features.jsonl` | `145607` rows | microbe features; later phase |

`reaction_features.npz` contains:

| Key | Shape | Dtype |
|---|---:|---|
| `example_id` | `(145607,)` | object |
| `rhea_id` | `(145607,)` | int64 |
| `uniprot_id` | `(145607,)` | object |
| `cano_rxn_smiles` | `(145607,)` | object |
| `drfp` | `(145607, 2048)` | float32 |
| `substrate_reacting_center_indices` | `(145607,)` | object |
| `product_reacting_center_indices` | `(145607,)` | object |

GVP status in this package:

```text
features/enzyme/gvp_sharded_pool/gvp_full_pool_upload_manifest.json
```

The manifest records:

| Item | Recorded value |
|---|---:|
| selected training UIDs | `107731` |
| intended upload files | `194` |
| intended total upload bytes | `29634575395` bytes |
| intended total upload size | about `27.6 GiB` |
| first upload file | `features/enzyme/gvp_sharded_pool/gvp_protein_feature.pt` |
| last upload file | `features/enzyme/gvp_sharded_pool/shards/gvp_part_0191.pt` |

Important interpretation:

```text
The local clean package keeps the GVP upload manifest and selected UID list, but
it does not currently contain the full 27.6 GiB GVP shard payload. Therefore it
is not sufficient by itself for an original EnzymeCAGE full training run.
```

This local package is useful for report examples and data inventory. It is not
the full original-EnzymeCAGE `pt/pkl` training directory by itself.

### 3.3 Local Original-EnzymeCAGE-Style Assets

Path:

```text
data/processed/rhea/2026-01-21/feature/reaction
```

Audited local reaction-side assets:

| Asset | Path | Size / count |
|---|---|---:|
| DRFP dictionary | `drfp/rxn2fp.pkl` | `28M`, `12187` dict keys, vectors shape `(2048,)` |
| reacting center dictionary | `reacting_center/reacting_center.pkl` | about `3.1M`, `11418` dict keys |
| molecule conformations | `molecule_conformation/` | `48M`, `10193` SDF files |
| molecule index | `molecule_conformation/mol2id.csv` | `10194` lines including header |

Local protein-side original-style assets are not fully present locally. The
local `data/processed/rhea/2026-01-21/feature/protein/ESM-C_600M` directory is
only `16K` and currently contains no full feature payload files. There are
benchmark node-feature examples under `ESM-C_600M_benchmark`, but those are not
the full original training features. Protein-side original-style assets must
therefore be confirmed on cloud/HPC before training.

Original EnzymeCAGE requires these protein-side files before a real run:

| Required original input | Original config key | Current local status |
|---|---|---|
| GVP protein graph feature mapping or sharded wrapper | `protein_gvp_feat` | not fully present locally; clean-package manifest records a 27.6 GiB intended shard upload |
| sequence-level ESM feature pickle | `esm_mean_feature` | not present locally in full form |
| pocket-node ESM feature mapping or sharded wrapper | `esm_node_feature` | not present locally in full form |

### 3.4 300-Example Package Status

Path:

```text
custom/github_upload/reaction_enzyme_microbe_300_examples_2026-06-01
```

Current local size: `452M`.

Related ZIP with ESM-C payload:

```text
custom/github_upload/reaction_enzyme_microbe_300_examples_2026-06-01_FULL_WITH_ESMC.zip
```

ZIP size: `436M`; ZIP entries: `1744`.

Observed local file counts:

| Item | Count |
|---|---:|
| files under `features/enzyme/` | `1348` |
| GVP-related files | `300` |
| ESM-related files | `786` |

Interpretation:

```text
The 300-example package is useful historical evidence and a possible conversion
source, but it is no longer the main teacher-facing mini example. The current
teacher-facing EnzymeCAGE mini example is the HPC-returned 20-pair complete
package under
`original_enzymecage_integration/examples/enzymecage_20pair_complete/`.
The 300-example GVP/ESM assets are stored as per-example `.npz` / `.npy` files
and metadata, not as the exact `gvp_protein_feature.pt`, `seq2feature.pkl`, and
`esm_node_feature.pt` mapping objects expected by original
`create_geometric_dataset`.
```

Therefore, for the final GitHub package:

- keep the 300-example package only as background / possible conversion source;
- use the returned 20-pair package as the categorized original-format example;
- keep the 20-pair package marked as structurally validated locally, not as a
  full PyTorch Geometric forward pass.

### 3.5 LucaPCycle Local Sample And Full HPC Feature State

Local sample:

```text
custom/docs/bio_vector/sample20_lucapcycle_embeddings.npz
custom/docs/bio_vector/sample20_lucapcycle_feature_manifest.csv
```

Sample20 NPZ contents:

| Key | Shape | Dtype | Training use |
|---|---:|---|---|
| `uids` | `(20,)` | object | UID join key |
| `seqs` | `(20,)` | object | sequence reference |
| `prob` | `(20,)` | float64 | audit/prediction only, not a feature |
| `label` | `(20,)` | int32 | audit/prediction only, not a feature |
| `concat_pooled_vec` | `(20, 512)` | float32 | recommended first added LucaPCycle feature |
| `embedding_pooled_vec` | `(20, 2560)` | float32 | M1 feature / ablation |
| `seq_pooled_vec` | `(20, 1024)` | float32 | M2 feature / ablation |
| `seq_matrix_max` | `(20, 1024)` | float32 | extra matrix-pooled feature; not primary plan |
| `seq_matrix_mean` | `(20, 1024)` | float32 | extra matrix-pooled feature; not primary plan |
| `embedding_matrix_max` | `(20, 2560)` | float32 | extra matrix-pooled feature; not primary plan |
| `embedding_matrix_mean` | `(20, 2560)` | float32 | extra matrix-pooled feature; not primary plan |

Full LucaPCycle feature root on HPC:

```text
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
```

Recorded full LucaPCycle audit:

| Item | Recorded value |
|---|---:|
| total UIDs | `195743` |
| shard count | `196` |
| total size | about `3.3G` |
| failed shards | `0` |
| duplicate UIDs | `0` |
| M1 key | `embedding_pooled_vec`, `(N, 2560)` |
| M2 key | `seq_pooled_vec`, `(N, 1024)` |
| fusion key | `concat_pooled_vec`, `(N, 512)` |

The full LucaPCycle root is not copied locally. For full training, it should be
used from HPC or copied as a teacher-approved subset only.

### 3.6 Recorded HPC / Cloud Data State

The full large training run is expected to happen on HPC, not from this local
machine.

Recorded HPC paths:

```text
LucaPCycle full feature root:
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812

legacy full-data workspace name:
/public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04

full training data directory:
/public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL
```

Recorded full training data stats:

| Item | Recorded value |
|---|---:|
| training examples | `145607` |
| unique training UniProt IDs | `107731` |
| reaction DRFP shape | `(145607, 2048)` |
| enzyme metadata rows | `145607` |
| microbe rows | `145607` |
| prior ESM-C loaded rows | `145607 / 145607` |
| cloud ESM-C ZIP count | `108` |
| cloud ESM-C ZIP total size | `164.13 GB` |
| cloud ESM-C UID coverage | `107731 / 107731` |
| recorded full GVP upload size | about `27.6 GiB` |

Important:

- The path name contains `bio_vector` because of prior workspace history.
- For this report, that path is treated as a data location / evidence source,
  not as the current training model line.

The old local full tar is not present locally:

```text
custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL_WITH_GVP_NO_ESMC.tar
```

Its checksum record is still present:

```text
custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL_WITH_GVP_NO_ESMC.tar.sha256
```

Recorded checksum:

```text
1cd69d38955f5b76e0b645d91d14d8a14473fa3c153c55a3cff7713da4c0f206
```

This means the final report should not claim that the 32G no-ESM-C tar is
available locally. Any full original-EnzymeCAGE run should be based on the
verified HPC extracted directory after a live preflight.

### 3.7 Train-Ready Status By Asset Group

| Asset group | Current status | Can original `train.py` use directly now? |
|---|---|---|
| root original code and configs | present locally | yes, code is inspectable |
| original reaction-side RHEA assets under `data/processed/rhea/.../feature/reaction` | present locally | partially yes for reaction side only |
| original protein-side GVP/ESM full features | not fully present locally | no |
| clean local `145607` package | present locally | no, not without conversion/HPC feature payloads |
| 300-example package | present locally | not yet; conversion or original-format extraction needed |
| LucaPCycle sample20 | present locally | useful for schema/examples, not full training |
| LucaPCycle full `195743` feature root | recorded on HPC | yes after HPC path is verified and loader is added |
| microbe add-on | present locally | not part of current EnzymeCAGE enzyme model training |

### 3.8 Missing / Must Re-Audit Before Training

Before any original-EnzymeCAGE-based training, HPC must run a live preflight:

1. verify LucaPCycle feature root exists;
2. count `196` shard NPZ files;
3. verify full row count `195743`;
4. verify original-EnzymeCAGE-required training tables and split files:
   `train.csv`, `valid.csv`, and `test.csv`;
5. verify original DRFP dictionary, molecule conformations, and reacting center
   dictionary in the path format required by `config/train/pretrain/seed_42.yaml`;
6. verify GVP and ESM feature paths and formats:
   `gvp_protein_feature.pt`, `seq2feature.pkl`, and `esm_node_feature.pt` or
   accepted sharded wrappers;
7. verify that GVP node counts and pocket-node ESM node counts match for a
   sampled set of UIDs;
8. join training UniProt IDs against LucaPCycle UIDs;
9. report missing IDs and coverage percentage;
10. check LucaPCycle feature shapes and finite values for selected feature key;
11. stop before training if coverage, shape, or loader compatibility is wrong.

The small GitHub example requested from HPC has now been returned and unpacked:

```text
custom/github_upload/lucapcycle-seqmatrix-enzyme-features/original_enzymecage_integration/examples/enzymecage_20pair_complete/
```

It contains 20 reaction-enzyme pairs from 5 reaction groups, split as 12 train,
4 valid, and 4 test rows. It includes original EnzymeCAGE input files
(`rxn2fp.pkl`, loader-compatible `reacting_center.pkl`, molecule SDFs,
`gvp_protein_feature.pt`, `seq2feature.pkl`, `esm_node_feature.pt`) plus a
LucaPCycle subset NPZ containing M1 `(20, 2560)`, M2 `(20, 1024)`, and fusion
`(20, 512)` features.

Local structural smoke validation passed after transfer. Full PyTorch Geometric
dataset-load / one-batch forward validation was not run locally because this
environment lacks `torch`, `torch_geometric`, and `rdkit`, and the
LucaPCycle-patched loader/model still needs to be implemented.

## 4. LucaPCycle Feature Data

This section summarizes the LucaPCycle M1/M2 enzyme features that we propose to
add to original EnzymeCAGE. The source package used here is:

```text
custom/github_upload/lucapcycle-seqmatrix-enzyme-features
```

The same content is also kept in:

```text
custom/docs/enzyme_feature_expansion/lucapcycle_seq_matrix_feature_delivery_package_20260629
```

The feature export was designed to solve one specific problem: earlier
prediction CSV files only had `seq_id`, `seq`, `prob`, and `label`, which are
not enzyme feature vectors. The accepted LucaPCycle export instead calls the
official LucaProt `seq_matrix` model with `return_embedding=True` and saves
hidden representations for downstream training.

Boundary declarations from the package:

| Boundary item | Status |
|---|---|
| feature export executed | yes |
| model training executed during feature export | no |
| prediction CSV used as feature | no |
| official LucaPCycle source modified | no |
| manual tokenization / monkey patch / subclass route used | no |
| raw token-level matrices saved | no |
| pooled M1/M2/fusion features saved | yes |

### 4.1 Feature Generation Route

The package describes the route as:

```text
UniProt ID + amino acid sequence
  -> official LucaPCycle Encoder
  -> official BatchConverter
  -> LucaProt seq_matrix model
  -> model(..., return_embedding=True)
  -> embedding_info
  -> exported pooled M1 / M2 / fusion feature arrays
```

The relevant model context from the audit:

| Item | Value |
|---|---|
| input type | `seq_matrix` |
| LLM / matrix branch | `esm2_t36_3B_UR50D` |
| official Encoder used | yes |
| official BatchConverter used | yes |
| `return_embedding=True` used | yes |

This matters because LucaPCycle M1 is not the same as our existing ESM-C 600M
feature. M1 comes from the LucaPCycle ESM2-3B matrix branch; M2 comes from the
sequence/BPE branch; the fusion vector is LucaPCycle's model-internal fused
representation.

### 4.2 Full Feature Location And Gate Status

Full HPC feature root:

```text
/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812
```

Recorded validation gates:

| Gate | Scope | Status | Key result |
|---|---:|---|---|
| F1 | sample20 | PASS | M1 `(20,2560)`, M2 `(20,1024)`, fusion `(20,512)` |
| F2 | pilot100 | PASS | threshold fixed to `0.2`; M1/M2/fusion present |
| F3 | full195743 | PASS | `196` shards, `195743` rows, no failed/missing shards |

Recorded Gate F3 full export status:

| Item | Value |
|---|---:|
| expected rows | `195743` |
| actual rows | `195743` |
| shards | `196` |
| regular shard shape | `(1000, D)` |
| final shard shape | `(743, D)` |
| failed shards | `0` |
| missing shards | `0` |
| duplicate UID count | `0` |
| UID order matches full manifest | `True` |
| UID set matches full manifest | `True` |
| total size | `3.3G` |
| training executed | `no` |
| prediction CSV used as feature | `no` |
| independent NPZ validation | PASS |

The shard layout is:

```text
195743 = 195 * 1000 + 743
```

So regular shards have 1000 proteins and the final shard has 743 proteins.

### 4.3 NPZ Schema

Shard NPZ files are named:

```text
outputs/shards/shard_000000.npz
...
outputs/shards/shard_000195.npz
```

Required NPZ keys per shard:

| Key | Type | Regular shard shape | Final shard shape | Meaning | Training use |
|---|---|---:|---:|---|---|
| `uids` | object/string | `(1000,)` | `(743,)` | UniProt IDs | join key |
| `seqs` | object/string | `(1000,)` | `(743,)` | amino acid sequences | metadata/audit |
| `prob` | numeric | `(1000,)` | `(743,)` | LucaPCycle classifier probability | no, audit only |
| `label` | int | `(1000,)` | `(743,)` | LucaPCycle audit label, threshold `0.2` | no, audit only |
| `embedding_pooled_vec` | float32 | `(1000,2560)` | `(743,2560)` | M1 enzyme feature | yes, ablation |
| `seq_pooled_vec` | float32 | `(1000,1024)` | `(743,1024)` | M2 enzyme feature | yes, ablation |
| `concat_pooled_vec` | float32 | `(1000,512)` | `(743,512)` | fused M1+M2 representation | recommended primary |

Optional matrix-pooled arrays are present in sample outputs:

| Key | Shape in sample20 | Current policy |
|---|---:|---|
| `seq_matrix_max` | `(20, 1024)` | keep for audit, not primary EnzymeCAGE plan |
| `seq_matrix_mean` | `(20, 1024)` | keep for audit, not primary EnzymeCAGE plan |
| `embedding_matrix_max` | `(20, 2560)` | keep for audit, not primary EnzymeCAGE plan |
| `embedding_matrix_mean` | `(20, 2560)` | keep for audit, not primary EnzymeCAGE plan |

### 4.4 Feature Definitions

| Feature key | Name used here | Meaning | Per-protein shape | Full matrix shape |
|---|---|---|---:|---:|
| `embedding_pooled_vec` | M1 | ESM2-3B matrix branch pooled representation | `(2560,)` | `(195743, 2560)` |
| `seq_pooled_vec` | M2 | sequence/BPE branch pooled representation | `(1024,)` | `(195743, 1024)` |
| `concat_pooled_vec` | fusion | model-internal fused M1+M2 representation, final classifier input feature | `(512,)` | `(195743, 512)` |

Full independent validation statistics:

| Feature | Rows | Dim | dtype | NaN | Inf | Mean | Std | Min | Max |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| M1 `embedding_pooled_vec` | `195743` | `2560` | float32 | `0` | `0` | `0.002145` | `0.197037` | `-3.582010` | `14.365100` |
| M2 `seq_pooled_vec` | `195743` | `1024` | float32 | `0` | `0` | `0.001064` | `0.878254` | `-4.843460` | `5.140375` |
| fusion `concat_pooled_vec` | `195743` | `512` | float32 | `0` | `0` | `-0.030418` | `0.792384` | `-1.000000` | `1.000000` |

The output root is only about `3.3G` because it stores one fixed-size pooled
vector per protein, not raw token-level matrices:

```text
M1:     2560 float32
M2:     1024 float32
fusion:  512 float32
total:  4096 float32 values per protein
```

### 4.5 Local Sample20 Audit

| Key | Shape | dtype |
|---|---:|---|
| `uids` | `(20,)` | object |
| `seqs` | `(20,)` | object |
| `prob` | `(20,)` | float64 |
| `label` | `(20,)` | int32 |
| `concat_pooled_vec` | `(20, 512)` | float32 |
| `embedding_pooled_vec` | `(20, 2560)` | float32 |
| `seq_pooled_vec` | `(20, 1024)` | float32 |

Local sample20 validation:

| Feature | Shape | Finite | NaN | Inf | Std |
|---|---:|---|---:|---:|---:|
| M1 `embedding_pooled_vec` | `(20, 2560)` | True | `0` | `0` | `0.22855343` |
| M2 `seq_pooled_vec` | `(20, 1024)` | True | `0` | `0` | `0.87825406` |
| fusion `concat_pooled_vec` | `(20, 512)` | True | `0` | `0` | `0.789419` |

Sample20 UID checks:

| Check | Value |
|---|---|
| UID count | `20` |
| unique UIDs | `20` |
| UID order matches sample manifest | `True` |
| UID set matches sample manifest | `True` |

### 4.6 Recommended Primary Feature For EnzymeCAGE

My recommendation for the first teacher-reviewed EnzymeCAGE integration is:

```text
use concat_pooled_vec as the primary added LucaPCycle feature
```

Reasons:

- It is LucaPCycle's own fused representation of the M1 and M2 branches.
- It has only `512` dimensions, much smaller than M1 `2560` or M1+M2 raw
  concatenation `3584`.
- It should be easier to add to original EnzymeCAGE without making the final
  MLP input layer too large.
- It lowers memory and overfitting risk for the first pilot.
- It still lets us keep M1 and M2 for ablation, so the teacher can check
  whether either branch is independently useful.

Features to keep for ablation:

| Experiment feature | Dim | Purpose |
|---|---:|---|
| `embedding_pooled_vec` | `2560` | test M1 / ESM2-3B matrix branch contribution |
| `seq_pooled_vec` | `1024` | test M2 / sequence-BPE branch contribution |
| `concat_pooled_vec` | `512` | test LucaPCycle fused representation |
| M1 + M2 raw concat | `3584` | optional, only if teacher wants a high-dimensional branch comparison |

Features not to use as EnzymeCAGE training inputs:

| Field | Reason |
|---|---|
| `prob` | classifier output / audit probability, not an enzyme representation |
| `label` | audit label derived from probability threshold, not an enzyme representation |
| `seqs` | metadata; original EnzymeCAGE already carries sequence for ESM lookup |

### 4.7 Loading Policy For Full Training

The provided example loader:

```text
custom/github_upload/lucapcycle-seqmatrix-enzyme-features/lucapcycle_feature_export/scripts/load_feature_shards_example.py
```

shows how to read all shards and concatenate one feature key. For full
EnzymeCAGE training, I recommend a UID-indexed or lazy shard loader instead of
unconditionally loading every feature matrix into RAM, especially if we test
M1 or M1+M2.

Required loader behavior:

- accept only one of `embedding_pooled_vec`, `seq_pooled_vec`,
  `concat_pooled_vec`;
- strip a leading `>` from UIDs if present;
- build a UID-to-feature mapping or lazy UID-to-shard index;
- check dtype is float32;
- check feature dimension matches config;
- check finite values;
- fail before training if any selected training UID is missing;
- report join coverage against original EnzymeCAGE training UIDs.

### 4.8 Teacher-Facing Recommendation

Proposed teacher decision:

```text
Primary implementation:
  original EnzymeCAGE + LucaPCycle concat_pooled_vec

Required ablations:
  original EnzymeCAGE without LucaPCycle
  original EnzymeCAGE + M1 embedding_pooled_vec
  original EnzymeCAGE + M2 seq_pooled_vec
  original EnzymeCAGE + fusion concat_pooled_vec

Optional later ablation:
  original EnzymeCAGE + raw M1+M2 concat, if memory and overfitting risk are acceptable
```

This recommendation is not a final decision. The teacher should decide whether
the first pilot should use the compact fusion feature only or include separate
M1/M2 branch experiments immediately.

## 5. Proposed Original-EnzymeCAGE Integration Points

This section maps the LucaPCycle integration onto the actual original
EnzymeCAGE source code. The safest first implementation is not to rewrite the
GVP / ESM / reaction attention machinery. Instead, add LucaPCycle as an
additional row-level enzyme feature branch after the existing original feature
streams are computed.

Recommended first design:

```text
original EnzymeCAGE streams:
  structure/pocket interaction stream
  + sequence-level ESM stream
  + DRFP reaction stream
new stream:
  + projected LucaPCycle UID-level feature
final:
  concatenate all enabled streams -> final MLP -> one logit
```

This design is easy for the teacher to audit because it keeps the original
EnzymeCAGE mechanism intact and makes the new feature contribution explicit.

### 5.1 Files That Must Change

| File | Required change | Why it is required |
|---|---|---|
| `config/train/pretrain/*.yaml` or new config | add LucaPCycle flags, feature root, feature key, feature dim, missing policy | config must describe which LucaPCycle representation is used |
| `utils.py::check_files` | validate `lucapcycle_feature_root` when `use_lucapcycle=True` | original check only knows old paths |
| `train.py::main` | pass LucaPCycle args into model and dataset; add `lucapcycle_feature` to `follow_batch` | original train entry constructs `EnzymeCAGE` directly and controls batching |
| `enzymecage/dataset/geometric.py` | load LucaPCycle shards/mapping; join by `UniprotID`; attach feature to each `HeteroData` row | original dataset knows only GVP, ESM, DRFP, molecules, reacting centers |
| new helper module, suggested `enzymecage/dataset/lucapcycle.py` | implement NPZ shard index / lazy loader / audit helpers | keeps shard loading separate from geometric molecule/protein logic |
| `enzymecage/model.py::EnzymeCAGE.__init__` | add `use_lucapcycle`, `lucapcycle_dim`, projection layer, and update `in_feat_dim` | final MLP input dimension must match concatenated features |
| `enzymecage/model.py::EnzymeCAGE.forward` | read/batch LucaPCycle feature, project it, append to `all_features` | otherwise feature never reaches prediction head |
| checkpoint loading in `train.py` | add compatible partial loading option | original strict `load_state_dict` fails after dimensions change |
| `infer.py` | mirror config/model/dataset/follow_batch changes | trained LucaPCycle model must later be inferable with the same features |

Important boundary:

```text
Do not treat the YAML `model` field as a real training switch in root train.py.
The current train.py imports Baseline but always constructs EnzymeCAGE and always
calls create_geometric_dataset.
```

### 5.2 Source Code Modification Checklist For Teacher Review

This is the concrete source-code checklist to give the teacher. The goal is not
to implement all options immediately. The goal is to show exactly where the
original code must change, why the change is needed, and what decision the
teacher should review.

| Source location | Current behavior | Required change | Why change is needed | If not changed | Teacher review point |
|---|---|---|---|---|---|
| `config/train/pretrain/seed_42.yaml` and new experiment YAMLs | only original flags exist: `use_structure`, `use_esm`, `use_drfp`, `use_prods_info` | add LucaPCycle fields: `use_lucapcycle`, `lucapcycle_feature_root`, `lucapcycle_feature_key`, `lucapcycle_dim`, `lucapcycle_project_dim`, `lucapcycle_missing_policy`, `pretrain_load_mode` | training run must record which LucaPCycle representation and dimension are used | runs become unreproducible or hard-coded | choose first feature key, projection dim, missing-data policy |
| `utils.py::check_files`, lines 11-31 | checks only old paths: split CSV, DRFP, GVP, ESM, molecule conformation, reaction center | if `use_lucapcycle=True`, assert `lucapcycle_feature_root` exists and has `outputs/shards` | fail before training if feature root is wrong | path errors appear late in dataset construction or forward pass | whether to require strict local path existence or allow remote/HPC-only path in report mode |
| `train.py::main`, lines 64 and 104-106 | `follow_batch` lacks `lucapcycle_feature` | append `lucapcycle_feature` when `use_lucapcycle=True` | PyG needs `lucapcycle_feature_batch` to restore `[batch, dim]` | forward cannot safely batch row-level LucaPCycle vectors | approve row-level vector batching pattern |
| `train.py::main`, lines 68-78 | `EnzymeCAGE(...)` receives only old model flags | pass `use_lucapcycle`, `lucapcycle_dim`, `lucapcycle_project_dim` | model must allocate projector and update MLP input dimension | new feature is loaded but never used | approve projected-branch first implementation |
| `train.py::main`, lines 93-102 | `create_geometric_dataset(...)` receives only old feature paths | pass LucaPCycle feature root/key/dim/missing policy into dataset creation | dataset must attach `data.lucapcycle_feature` for each row | model expects feature but batch does not contain it | approve fail-fast missing policy versus dropping missing rows |
| `train.py`, lines 80-83 | pretrained checkpoint is loaded with strict `model.load_state_dict(pretrain_model)` | implement compatible-only loading that filters same-shape keys and reports skipped keys | adding LucaPCycle changes first MLP layer and adds projector params | transfer-learning run fails immediately with size mismatch | decide whether pilot uses from-scratch or compatible partial initialization |
| new helper `enzymecage/dataset/lucapcycle.py` | no LucaPCycle NPZ loader exists | create UID-indexed lazy shard loader for `outputs/shards/shard_*.npz` | LucaPCycle features are NPZ shards, not old torch `.pt` mappings | ad hoc loading in dataset becomes slow and hard to audit | approve lazy loader versus eager full load |
| `enzymecage/dataset/geometric.py::GeometricDataset.__init__`, lines 138-187 | constructor stores old feature dicts only | accept LucaPCycle mapping/loader; store feature key/dim/missing policy; validate selected rows | row-level LucaPCycle lookup needs dataset state | `get()` cannot retrieve feature by UID | approve whether validation happens at split construction or per item |
| `enzymecage/dataset/geometric.py::get`, lines 298-348 | attaches `reaction_feature`, `esm_feature`, GVP, pocket-node ESM, substrate/product graphs | attach `data.lucapcycle_feature` as a float tensor keyed by `UniprotID` | forward can only use tensors present on `HeteroData` | model has no LucaPCycle input | approve field name and tensor shape convention |
| `enzymecage/dataset/geometric.py::load_geometric_dataset`, lines 359-372 | filters by split UID ∩ GVP keys ∩ pocket-node ESM keys | when LucaPCycle is enabled, audit or filter by LucaPCycle UID coverage too | prevent silent missing-feature runtime errors | sample counts and feature coverage become unclear | approve strict error versus explicit row dropping |
| `enzymecage/dataset/geometric.py::create_geometric_dataset`, lines 376-399 | loads GVP and pocket-node ESM once, then builds train/valid/test | load/create LucaPCycle loader once and pass to all splits | avoid re-scanning 196 shards for every split/object | slow startup and inconsistent mapping | approve one shared loader for all splits |
| `enzymecage/model.py::EnzymeCAGE.__init__`, lines 119-132 | constructor has no LucaPCycle flags | add `use_lucapcycle`, `lucapcycle_dim`, `lucapcycle_project_dim` | model must know whether to allocate and use new branch | config cannot control model | approve branch parameters |
| `enzymecage/model.py`, lines 156-202 | `in_feat_dim` includes ESM, structure, DRFP only; mutates `hidden_dims[0]` | add projected LucaPCycle dim to `in_feat_dim`; copy `hidden_dims` before mutation | final MLP first layer must match concatenated features; avoid mutable default-list side effects | shape mismatch at MLP or hidden dimension leakage across instances | approve projection dim and whether to clean mutable default now |
| `enzymecage/model.py`, lines 206-223 | final MLP is created using old `hidden_dims[0]` | rebuild first BatchNorm/Linear with new `in_feat_dim` | MLP input dimension changes | checkpoint and forward fail | approve reinitializing first MLP layer in transfer runs |
| `enzymecage/model.py::forward`, lines 299-305 | appends ESM mean and DRFP row-level features with `to_dense_batch` | add analogous LucaPCycle branch: `to_dense_batch(data.lucapcycle_feature, data.lucapcycle_feature_batch)`, projector, append to `all_features` | new feature must enter `all_features` before final concat | training ignores LucaPCycle even if loaded | approve whether addition happens after original streams or earlier enzyme fusion |
| `enzymecage/model.py::forward`, line 310 | concatenates all enabled features | add shape assertions or debug logging in smoke mode | catches wrong `[batch, dim]` before MLP | hard-to-read matrix multiplication errors | approve smoke/debug print policy |
| `infer.py`, lines 38-65 and 87 | inference has same old model/dataset/follow_batch path | mirror training changes in model construction, dataset loading, and `follow_batch` | trained LucaPCycle model must be usable for prediction | training succeeds but inference fails | approve whether inference support is in first code patch or immediately after training patch |
| `enzymecage/baseline.py` and `enzymecage/dataset/baseline.py` | baseline supports ESM mean + DRFP only and is not used by root `train.py` | do not modify for first original-EnzymeCAGE integration unless teacher requests true ESM-only/Luca-only baselines | avoids scope creep; baseline is a different training path | ablation labels become confusing | decide whether baseline-style Luca-only experiments are required |
| smoke-test script, new later | no one-batch LucaPCycle smoke test exists | add a small test/utility that builds dataset, one batch, one forward, one loss | catches path/shape/batching/checkpoint mistakes before HPC run | failures appear after long queue time | approve required smoke-test artifact for GitHub package |

Recommended teacher-facing default:

```text
Approve only the projected final-feature LucaPCycle branch for the first patch.
Keep parallel/gated fusion and baseline-style Luca-only models as later options
unless the teacher explicitly wants them in the first implementation.
```

### 5.3 Config Changes

Suggested new YAML fields:

```yaml
use_lucapcycle: true
lucapcycle_feature_root: /path/to/gateF3_full195743_embeddings_20260628_195812
lucapcycle_feature_key: concat_pooled_vec
lucapcycle_dim: 512
lucapcycle_project_dim: 128
lucapcycle_join_key: UniprotID
lucapcycle_missing_policy: error
lucapcycle_loader_mode: lazy_uid_index
pretrain_load_mode: compatible_only
```

Allowed feature keys:

| `lucapcycle_feature_key` | Required `lucapcycle_dim` | Intended use |
|---|---:|---|
| `concat_pooled_vec` | `512` | recommended first feature |
| `embedding_pooled_vec` | `2560` | M1 ablation |
| `seq_pooled_vec` | `1024` | M2 ablation |

Why `lucapcycle_missing_policy: error` is recommended:

- original geometric loader silently filters by GVP and pocket-node ESM UID
  intersection;
- missing ESM mean silently becomes a zero vector;
- adding another silent fallback would make coverage problems hard to diagnose;
- for a teacher-reviewed training run, missing LucaPCycle features should fail
  during preflight or dataset construction, not halfway through training.

### 5.4 LucaPCycle Loader Design

The full LucaPCycle feature root stores shard NPZ files under:

```text
FEATURE_ROOT/outputs/shards/shard_000000.npz
...
FEATURE_ROOT/outputs/shards/shard_000195.npz
```

The existing EnzymeCAGE sharded loader in `enzymecage/dataset/sharded_protein.py`
loads torch `.pt` shards via manifest wrappers. LucaPCycle shards are NPZ files,
so they should get a small separate loader instead of forcing them into the GVP
loader.

Recommended loader behavior:

1. scan `outputs/shards/shard_*.npz` once;
2. validate `feature_key` is one of the three allowed keys;
3. build a UID-to-`(shard_path, row_index)` map;
4. strip leading `>` from UIDs if present;
5. cache the most recently used shard, similar to `LazyShardMapping`;
6. return one `float32` vector for a UID;
7. expose `keys()` and `__contains__` for coverage checks;
8. provide an audit function that reports total UIDs, duplicate UIDs, feature
   shapes, dtype, finite status, and missing training UIDs.

Memory note:

| Feature | Approx full raw payload |
|---|---:|
| `concat_pooled_vec` | about `195743 * 512 * 4` bytes, roughly `0.4 GB` |
| `seq_pooled_vec` | about `0.8 GB` |
| `embedding_pooled_vec` | about `1.9 GB` |
| all three pooled features | about `3.2 GB` |

For `concat_pooled_vec`, eager loading may be acceptable on HPC. For M1 or
all-feature ablations, a lazy UID-indexed loader is safer.

### 5.5 Dataset Changes

Current source facts:

- `train.py` calls `create_geometric_dataset(...)` with only old feature paths.
- `create_geometric_dataset` loads GVP and pocket-node ESM once, then builds
  train/valid/test datasets.
- `load_geometric_dataset` filters rows by UID intersection of split CSV, GVP
  keys, and pocket-node ESM keys.
- `GeometricDataset.get(idx)` creates `HeteroData` and attaches `reaction_feature`
  and `esm_feature` as row-level vectors.

Needed signature change:

```python
create_geometric_dataset(...,
    lucapcycle_feature_root=None,
    lucapcycle_feature_key=None,
    lucapcycle_dim=None,
    lucapcycle_missing_policy="error",
)
```

`load_geometric_dataset` and `GeometricDataset.__init__` need matching optional
arguments. When `use_lucapcycle=True`, the split dataframe should be checked
against LucaPCycle UID coverage before dataset objects are returned.

Recommended row attachment in `GeometricDataset.get(idx)`:

```python
data.lucapcycle_feature = torch.as_tensor(
    self.lucapcycle_feature[uniprot_id],
    dtype=torch.float,
)
```

Validation before training:

| Check | Reason |
|---|---|
| every selected UID has LucaPCycle feature | avoid hidden sample loss or runtime `KeyError` |
| vector shape equals configured dim | avoid model input mismatch |
| dtype is float32 or converted to float32 | match model tensors |
| all values finite | avoid NaN/Inf training corruption |
| UID coverage reported for train/valid/test separately | teacher needs exact coverage |

Coverage policy should be explicit:

```text
Recommended first run: fail if any row kept by original GVP/ESM filtering lacks
LucaPCycle feature.
Alternative only if teacher approves: drop missing LucaPCycle rows and report the
exact removed row/UID counts.
```

### 5.6 Dataloader / `follow_batch` Change

Original `train.py` uses:

```python
follow_batch = ["protein", "reaction_feature", "esm_feature", "substrates", "products"]
```

This is essential because `reaction_feature` and `esm_feature` are stored as
one-dimensional row-level tensors. PyG concatenates them during batching, and
`follow_batch` creates `reaction_feature_batch` and `esm_feature_batch`. The
model then restores `[batch, dim]` with `to_dense_batch`.

Therefore, if LucaPCycle is attached as a one-dimensional row-level tensor, add:

```python
follow_batch = [
    "protein",
    "reaction_feature",
    "esm_feature",
    "lucapcycle_feature",
    "substrates",
    "products",
]
```

Then in the model:

```python
luca_feature, _ = to_dense_batch(
    data.lucapcycle_feature,
    data.lucapcycle_feature_batch,
)
```

Pitfall:

```text
If data.lucapcycle_feature is added to HeteroData but not added to follow_batch,
forward will not have data.lucapcycle_feature_batch, and a row-level 1D vector may
be batched in the wrong shape.
```

### 5.7 Model Changes: Recommended First Implementation

Add new constructor arguments to `EnzymeCAGE.__init__`:

```python
use_lucapcycle=False,
lucapcycle_dim=512,
lucapcycle_project_dim=128,
```

Add state:

```python
self.use_lucapcycle = use_lucapcycle
self.lucapcycle_dim = lucapcycle_dim
self.lucapcycle_project_dim = lucapcycle_project_dim
```

Add to `in_feat_dim` before constructing the final MLP:

```python
if self.use_lucapcycle:
    in_feat_dim += self.lucapcycle_project_dim
```

Recommended projection branch:

```python
self.lucapcycle_projector = nn.Sequential(
    nn.LayerNorm(lucapcycle_dim),
    nn.Linear(lucapcycle_dim, 256),
    nn.LeakyReLU(),
    nn.Dropout(dropout),
    nn.Linear(256, lucapcycle_project_dim),
    nn.LeakyReLU(),
)
```

Forward addition after the original streams:

```python
if self.use_lucapcycle:
    luca_feature, _ = to_dense_batch(
        data.lucapcycle_feature,
        data.lucapcycle_feature_batch,
    )
    luca_feature = self.lucapcycle_projector(luca_feature)
    all_features.append(luca_feature)
```

Default full-model dimension with recommended feature:

```text
Original default MLP input: 3456
Projected LucaPCycle concat feature: +128
New MLP input: 3584
```

If the teacher wants direct concatenation without projection:

| Feature | Direct added dim | New default MLP input |
|---|---:|---:|
| `concat_pooled_vec` | `512` | `3968` |
| `seq_pooled_vec` | `1024` | `4480` |
| `embedding_pooled_vec` | `2560` | `6016` |

My recommendation is projection first, because it keeps the final MLP size close
to the original and makes M1/M2/fusion ablations comparable by projecting them
to the same `lucapcycle_project_dim`.

Implementation pitfall in current `model.py`:

```text
hidden_dims` has a mutable default list and `hidden_dims[0] = in_feat_dim` mutates
it. When editing this code, copy the list inside __init__ before modifying it.
```

### 5.8 Alternative Fusion Designs

| Design | Where LucaPCycle enters | Pros | Cons | First-run recommendation |
|---|---|---|---|---|
| Final-feature projection + concat | after original streams, before final MLP | smallest change; easiest to debug; preserves original model | less biologically integrated | recommended first |
| Parallel enzyme branch | separate LucaPCycle encoder, fuse with enzyme representation before reaction decision | cleaner enzyme-side modeling | more code, more shape contracts, harder checkpoint loading | second round |
| Gated fusion | learn a gate between original enzyme stream and LucaPCycle stream | can learn when to trust each source | more parameters and harder interpretation | only after simple concat helps |
| Raw direct concat | append raw M1/M2/fusion vector directly | very simple | high-dimensional, overfitting/memory risk, big checkpoint mismatch | not first choice |

### 5.9 Checkpoint / Transfer-Learning Compatibility

Original `train.py` loads pretraining with:

```python
model.load_state_dict(pretrain_model)
```

This is strict and will fail once LucaPCycle adds new parameters or changes the
first MLP input dimension.

Also important:

```text
Even strict=False is not enough for same-name parameters with different shapes.
PyTorch still reports size mismatch for incompatible tensors.
```

Expected incompatible keys after adding projected LucaPCycle:

| Key group | Why incompatible |
|---|---|
| `lucapcycle_projector.*` | new keys do not exist in old checkpoint |
| first MLP BatchNorm, e.g. `mlp.0.0.*` | `BatchNorm1d(hidden_dims[0])` changes with input dim |
| first MLP Linear, e.g. `mlp.0.2.weight` | input dimension changes from 3456 to 3584 if projector dim is 128 |

Recommended loading policy:

1. load checkpoint to CPU;
2. compare checkpoint keys against current model state dict;
3. keep only keys that exist and have exactly matching shape;
4. skip incompatible keys with a printed JSON/table report;
5. call `model.load_state_dict(filtered_state, strict=False)`;
6. initialize new LucaPCycle projector and changed first MLP layer normally;
7. save the compatibility report with the checkpoint outputs.

Teacher-facing implication:

```text
Transfer learning is plausible for GVP encoder, SchNet molecule encoder,
attention blocks, and unchanged later MLP layers. It is not a one-line strict
load after adding LucaPCycle.
```

### 5.10 What Is Config-Only And What Is Not

| Desired experiment/change | Existing config only? | Why |
|---|---|---|
| original full EnzymeCAGE | yes | current config already uses structure + ESM + DRFP |
| remove sequence-level ESM mean | mostly yes | set `use_esm=False`, but pocket-node ESM remains in structure branch |
| remove DRFP | model flag yes, dataset still loads DRFP | set `use_drfp=False`, but dataset still needs `rxn_fp` unless loader is changed |
| remove whole structure branch | model flag yes, dataset still loads GVP/ESM/SDF | set `use_structure=False`, but `train.py` still calls geometric dataset |
| strict GVP-only | no | structure branch concatenates GVP with pocket-node ESM |
| true ESM-only using root `train.py` | no | root `train.py` does not switch to `Baseline`; geometric dataset still required |
| LucaPCycle concat/M1/M2 | no | requires config, file check, loader, follow_batch, model, checkpoint changes |
| LucaPCycle-only without original GVP/ESM assets | no | needs a lighter dataset path or explicit baseline-style dataset |
| transfer learning after LucaPCycle added | no | needs compatible partial checkpoint loading |

This table should be shown to the teacher because it prevents a misleading
"just change the YAML" plan.

### 5.11 Minimum Safe Implementation Order

Recommended coding order after teacher approval:

1. Add LucaPCycle config fields and `check_files` validation.
2. Add a standalone LucaPCycle NPZ shard loader with a coverage audit command.
3. Add dataset integration and fail-fast UID/shape/finite checks.
4. Add `lucapcycle_feature` to `follow_batch` in `train.py`.
5. Add model constructor args, projector, `in_feat_dim` update, and forward path.
6. Add compatible checkpoint loading with a saved compatibility report.
7. Mirror the same changes in `infer.py`.
8. Use the returned 20-pair original-format subset for smoke testing.
9. Run a one-batch CPU/GPU smoke test before any real training.
10. Run a small pilot before full `145607` training.

Minimum smoke-test checks:

| Check | Expected result |
|---|---|
| dataset length after original filtering | reported and nonzero |
| LucaPCycle UID coverage | 100% for retained rows, unless teacher approves dropping |
| first batch contains `lucapcycle_feature_batch` | yes |
| projected Luca tensor shape | `[batch_size, lucapcycle_project_dim]` |
| final concatenated feature dimension | matches printed `in_feat_dim` |
| forward pass output shape | `[batch_size]` |
| loss is finite | yes |
| one optimizer step | succeeds |

## 6. Ablation Design

The teacher asked whether we can compare only GVP, only ESM, and adding M1/M2.
Yes, but some settings need small code changes because original EnzymeCAGE
currently couples GVP output with pocket ESM node features inside the structure
branch.

Recommended ablation table:

| Experiment | Purpose | Code/config difficulty |
|---|---|---|
| E0: original full EnzymeCAGE | baseline: GVP + pocket ESM node + ESM mean + DRFP | existing config |
| E1: ESM mean + DRFP only | test sequence-level ESM contribution | can use baseline / `use_structure=False`, `use_esm=True`, `use_drfp=True` |
| E2: structure branch without ESM mean | tests GVP+pocket-node branch without global ESM mean | existing config with `use_esm=False`, but still includes pocket ESM node |
| E3: strict GVP-only + DRFP | isolate pure GVP | needs code change to remove or zero pocket ESM node |
| E4: Luca M1 + DRFP | test M1 alone | needs Luca loader + model |
| E5: Luca M2 + DRFP | test M2 alone | needs Luca loader + model |
| E6: Luca concat + DRFP | test fused Luca feature alone | needs Luca loader + model |
| E7: original full + M1 | additive M1 value | needs Luca loader + model |
| E8: original full + M2 | additive M2 value | needs Luca loader + model |
| E9: original full + concat | recommended first combined model | needs Luca loader + model |
| E10: original full + M1 + M2 / all | maximal enzyme feature test | only if memory allows |

The report should not overclaim before experiments. The point of ablation is to
show whether LucaPCycle adds information beyond original ESM/GVP.

## 7. Training Strategy And Parameter Recommendations

This section is a recommendation for teacher review, not a final training
command. The original EnzymeCAGE default parameters were designed for the
original feature set. After adding LucaPCycle, the model input dimension, data
join requirements, checkpoint compatibility, and memory use all change.

My current technical preference is:

```text
Use a transfer-learning / compatible-initialization pilot first if an original
EnzymeCAGE checkpoint is available and passes the key/shape compatibility
audit. Use from-scratch training as a control or fallback, not as the first
blind full-scale run.
```

The reason is practical: the original model already learned useful GVP,
pocket-ESM, molecule, reaction-center, and DRFP interactions. LucaPCycle is an
additional enzyme representation, so the first question should be whether it
adds signal beyond the original representation, not whether a much larger
randomly initialized model can eventually be tuned.

### 7.1 Strategy Decision Matrix

| Strategy | When to use | Main benefit | Main risk | Code requirement |
|---|---|---|---|---|
| From scratch | no reliable original checkpoint, or teacher wants a clean fully re-trained comparison | no checkpoint mismatch; all layers adapt together | expensive and harder to debug if performance drops | Luca loader/model changes only |
| Compatible partial initialization | original checkpoint exists and most encoder keys match | preserves original learned encoders; cheaper first pilot | needs careful key/shape filtering; changed MLP input cannot load directly | same-shape checkpoint loader |
| Freeze-then-unfreeze transfer learning | compatible checkpoint exists and teacher wants conservative adaptation | isolates new Luca projector first, then adapts original layers | can underfit if frozen too long | parameter groups and freeze schedule |
| Luca-only / lightweight branch | teacher wants to test LucaPCycle independent of GVP/ESM | simpler feature interpretation | no longer same architecture as original EnzymeCAGE; current geometric dataset is too heavy | larger dataset/model branch |

### 7.2 Recommended Primary Model Variant

First combined model to propose:

```text
Original EnzymeCAGE full feature setup
+ LucaPCycle concat_pooled_vec
```

Reason:

- `concat_pooled_vec` is already the LucaPCycle fused representation;
- it is `512` dimensions, smaller than M1 `2560` and M2 `1024`;
- it is likely easier to add through a small projection branch without making
  the final MLP too large;
- M1 and M2 should still be retained for ablation, not discarded.

Recommended first integration shape:

| Component | Default dimension before projection | Suggested projected dimension |
|---|---:|---:|
| Luca M1 `embedding_pooled_vec` | `2560` | `128` or `256` |
| Luca M2 `seq_pooled_vec` | `1024` | `128` or `256` |
| Luca fusion `concat_pooled_vec` | `512` | `128` |

For the first teacher-reviewed implementation, I recommend projecting
`concat_pooled_vec` from `512 -> 128`, then appending it to the existing final
feature vector. This keeps the change local and auditable. If validation shows
clear improvement, M1/M2 and gated fusion can be tested next.

### 7.3 Option A: From-Scratch Training

Pros:

- simplest to reason about;
- no checkpoint compatibility issue;
- all layers adapt jointly to the added feature.

Cons:

- expensive;
- may require more hyperparameter tuning;
- if it fails, it is harder to tell whether the problem is data join, model
  design, or training instability.

Suggested starting parameters:

| Parameter | Original default | Suggested pilot | Suggested full comparison |
|---|---:|---:|---:|
| `lr_init` | `3e-4` | compare `3e-4` and `1e-4` | choose by pilot validation AUC/loss stability |
| `batch_size` | `256` | start `32`, `64`, or `128` depending on GPU memory | use largest stable batch; record effective batch |
| `num_epochs` | `20` | smoke `1`, pilot `2-5` | `20`, with early stopping if added |
| dropout | `0.2` | keep `0.2` first | compare `0.2` vs `0.3` only if overfitting appears |
| optimizer | Adam, no weight decay | keep Adam first | optionally add `weight_decay=1e-5` or `1e-4` after pilot |
| scheduler | `0.95 ** epoch` LambdaLR | keep original first | keep unless pilot shows unstable convergence |
| seeds | `42` | `42` | at least `42`, plus 2 additional seeds for final teacher-facing comparison |

Important: the original code has no active gradient accumulation, no mixed
precision, and no gradient clipping. If memory requires a smaller batch, either
report the smaller true batch size honestly or implement gradient accumulation
before claiming an effective batch size of `256`.

### 7.4 Option B: Compatible Partial Initialization

This is the route I recommend trying first if we have a usable original
EnzymeCAGE checkpoint.

Pros:

- preserves learned original reaction/enzyme encoders;
- cheaper pilot;
- lets the new LucaPCycle projection learn without destroying the original
  representation immediately.

Cons:

- final MLP input shape changes, so strict checkpoint loading will fail;
- same-key shape mismatches must be filtered manually;
- teacher must approve which layers are frozen or trainable.

Required checkpoint procedure:

1. build the LucaPCycle-augmented model;
2. load the original checkpoint to CPU;
3. compare every checkpoint key against the new model state dict;
4. load only keys that exist and have exactly matching tensor shapes;
5. skip changed first-MLP keys and all new LucaPCycle keys;
6. save a compatibility report with loaded, skipped-shape, missing, and
   unexpected keys;
7. initialize the new Luca projector and changed MLP input layer normally.

Do not rely on plain `strict=False` alone. It still fails for same-name keys
whose tensor shapes changed.

### 7.5 Freeze / Unfreeze Schedule For Transfer Learning

Recommended staged pilot:

| Stage | Trainable parameters | Frozen parameters | Epochs | LR suggestion | Purpose |
|---|---|---|---:|---:|---|
| T0 smoke | all or only new branch | none or most original layers | 1 batch | `3e-4` for new layers | verify loader/forward/loss |
| T1 new-branch warmup | Luca projector + changed final MLP | GVP encoder, SchNet, attention blocks | `1-3` | new layers `3e-4` | learn how Luca feature enters final classifier |
| T2 partial unfreeze | Luca projector + final MLP + attention blocks | optionally keep GVP/SchNet frozen | `2-5` | new layers `1e-4` to `3e-4`, loaded layers `1e-5` to `5e-5` | adapt interaction layers carefully |
| T3 full fine-tune | all layers | none | teacher-approved full run | loaded layers lower than new layers | final comparison if pilot improves |

Parameter-group recommendation:

| Parameter group | Suggested LR | Notes |
|---|---:|---|
| LucaPCycle projector | `3e-4` initially | newly initialized |
| changed first MLP layer | `3e-4` initially | newly initialized because input dim changed |
| unchanged later MLP layers | `1e-4` to `3e-4` | load if shapes match |
| GVP encoder | `1e-5` to `5e-5` after unfreeze | do not disturb early unless needed |
| SchNet molecule encoder | `1e-5` to `5e-5` after unfreeze | same reason |
| attention / interaction blocks | `1e-5` to `5e-5` after unfreeze | can adapt after new branch stabilizes |

### 7.6 Parameters That Should Be Added To Config

These are not final names; they are proposed for teacher review.

| Config field | Example value | Why needed |
|---|---|---|
| `use_lucapcycle` | `True` | enable/disable new enzyme feature |
| `lucapcycle_feature_root` | full feature shard directory | locate M1/M2/fusion features |
| `lucapcycle_feature_key` | `concat_pooled_vec` | choose M1, M2, or fusion |
| `lucapcycle_input_dim` | `512` | validate feature shape |
| `lucapcycle_project_dim` | `128` | control added model size |
| `lucapcycle_missing_policy` | `fail` or `drop` | decide whether missing UIDs fail or are filtered |
| `checkpoint_load_mode` | `strict`, `compatible`, or `none` | avoid accidental strict-load failure |
| `freeze_schedule` | `none`, `new_branch`, `partial_unfreeze` | make transfer-learning plan reproducible |
| `weight_decay` | `0`, `1e-5`, or `1e-4` | optional regularization |
| `early_stopping_patience` | `3` to `5` | optional, if teacher wants early stopping |

### 7.7 Validation And Model Selection

Original EnzymeCAGE selects the best checkpoint by validation AUC. That should
remain the primary metric for continuity, but the report should also show more
context:

| Metric / artifact | Why |
|---|---|
| validation AUC using original per-reaction grouping | matches original training logic |
| validation loss | catches unstable training even when AUC is noisy |
| test AUC only on teacher-approved independent test split | avoid treating the default valid-as-test config as independent evidence |
| prediction table for valid/test | lets teacher inspect ranked candidates |
| join coverage report | confirms model compared the same rows across ablations |
| loaded/skipped checkpoint-key report | required for transfer-learning transparency |
| memory and runtime summary | needed before full HPC scaling |

For very small pilot subsets, per-reaction AUC may be `nan` if every reaction
group has one class. Therefore, pilot split construction must intentionally
include both positive and negative enzymes for evaluated reactions, or the
pilot should be treated as a smoke test rather than a metric comparison.

## 8. Required Pilot Sequence

Before any full training, run pilots in increasing scope. The goal is to catch
data-format and model-wiring errors before spending full HPC time.

### 8.1 P0: Coverage And File Preflight

Run before model training:

| Check | Required output |
|---|---|
| original split row counts | train/valid/test rows before filtering |
| UID coverage | CSV UIDs vs GVP, pocket-node ESM, LucaPCycle |
| sequence coverage | CSV sequences vs ESM mean pickle |
| reaction coverage | `CANO_RXN_SMILES` vs `rxn2fp.pkl` and `reacting_center.pkl` |
| molecule coverage | split molecules vs `mol2id.csv` and SDF/cache |
| Luca shape check | selected key has expected dim and finite float32 values |
| retained rows after all filters | exact count and percentage |

Full training should not start if the retained-row count is unexpectedly lower
than the original training baseline, unless the teacher explicitly approves the
filtering rule.

### 8.2 P1: One-Batch Smoke Test

Purpose: verify code wiring, not model quality.

Suggested setup:

| Item | Recommendation |
|---|---|
| rows | smallest balanced subset that can form one or two batches |
| batch size | `2` to `8` locally, or `16` on GPU |
| epochs | `1` or one manual optimizer step |
| required checks | dataset load, batch fields, forward output shape, finite loss, backward pass, optimizer step |

Pass criteria:

- `lucapcycle_feature` is present in the batch;
- final concatenated feature dimension equals printed `in_feat_dim`;
- output shape is `[batch_size]`;
- loss is finite;
- one optimizer step succeeds;
- checkpoint save/load path does not crash.

### 8.3 P2: 300-Row Or 1000-Row Pilot

Purpose: verify that training behaves sanely.

Suggested setup:

| Item | Recommendation |
|---|---|
| rows | `300` if using local/example package, otherwise `1000` from HPC |
| split | preserve reaction groups with positive/negative labels where possible |
| epochs | `2-5` |
| batch size | `16-64`, depending on memory |
| compared models | original full EnzymeCAGE vs original + Luca concat |

Pass criteria:

- no NaN/Inf in loss or predictions;
- validation metric can be computed or is explicitly marked smoke-only;
- original and Luca runs use identical retained rows;
- memory is measured and fits the intended GPU;
- checkpoint and prediction CSV are written.

### 8.4 P3: 5k / One-Shard Pilot

Purpose: estimate full-run stability and whether Luca features are worth
scaling.

Suggested setup:

| Item | Recommendation |
|---|---|
| rows | `5000` or one natural shard / reaction-balanced subset |
| epochs | `5-10` |
| compared models | original full, original + concat, and one teacher-selected M1 or M2 variant |
| strategy | compare from-scratch vs compatible partial initialization if checkpoint exists |

Pass criteria:

- original full baseline reproduces reasonable behavior;
- original + concat is not worse by obvious instability;
- join coverage remains high;
- memory/runtime estimate supports full `145607`-row training;
- teacher receives a compact pilot table before approving full run.

### 8.5 P4: Full Teacher-Approved Run

Only after P0-P3 pass:

| Item | Recommendation |
|---|---|
| rows | full retained training set, expected around `145607` rows before original feature filtering |
| feature | teacher-approved primary Luca feature, likely `concat_pooled_vec` first |
| seeds | at least `42`; add repeated seeds for final result if time allows |
| epochs | start from original `20`, with optional early stopping |
| outputs | checkpoints, config backup, metrics JSON, valid/test predictions, join report, checkpoint compatibility report |

Full-run claims should separate:

```text
1. performance against original full EnzymeCAGE;
2. additive value of LucaPCycle;
3. sensitivity to M1/M2/fusion choice;
4. whether transfer learning or from-scratch training was used.
```

## 9. Real Examples For GitHub Package

Important distinction:

```text
joined feature evidence != train-ready original-EnzymeCAGE mini dataset
```

The GitHub package now contains two kinds of examples:

1. `joined_evidence_overlap5/`: small joined evidence showing that selected
   reaction rows can be matched with LucaPCycle M1/M2/fusion arrays. This is
   evidence only and is not enough for original EnzymeCAGE training.
2. `enzymecage_20pair_complete/`: an HPC-returned original-format 20-pair
   subset containing the original EnzymeCAGE inputs plus the LucaPCycle subset
   arrays. This has passed local structural validation, but not a full PyTorch
   Geometric forward pass in this local environment.

### 9.1 Joined Evidence Examples

A small real example package has been generated and copied into the planned
GitHub repository:

```text
custom/github_upload/lucapcycle-seqmatrix-enzyme-features/original_enzymecage_integration/examples/joined_evidence_overlap5
```

Files:

| File | Meaning | Size |
|---|---|---:|
| `joined_overlap5_metadata.csv` | joined training row metadata, ESM/pocket status, Luca shapes | `1774` bytes |
| `joined_overlap5_vector_preview_first8.csv` | first 8 values of DRFP and Luca M1/M2/concat | `3019` bytes |
| `joined_overlap5_features.npz` | compact real feature arrays | `73879` bytes |
| `joined_overlap5_summary.json` | source paths and shape summary | `866` bytes |

The five joined UIDs are:

```text
A0A011QK89
A0A017SP50
A0A017SR40
O74945
Q6CPV1
```

Feature shapes in `joined_overlap5_features.npz`:

| Key | Shape | dtype |
|---|---:|---|
| `drfp` | `(5, 2048)` | float32 |
| `lucapcycle_m1` | `(5, 2560)` | float32 |
| `lucapcycle_m2` | `(5, 1024)` | float32 |
| `lucapcycle_concat` | `(5, 512)` | float32 |

These examples demonstrate that the reaction feature table and LucaPCycle enzyme
features can be joined by UniProt ID. They are **not enough for training**; they
are for GitHub demonstration and teacher inspection.

### 9.2 20-Pair Complete Original-Format Example

The HPC-returned example is included here:

```text
custom/github_upload/lucapcycle-seqmatrix-enzyme-features/original_enzymecage_integration/examples/enzymecage_20pair_complete/
```

Contents:

| Folder / file | Meaning |
|---|---|
| `splits/train.csv`, `splits/valid.csv`, `splits/test.csv` | 12 / 4 / 4 row split, grouped by reaction |
| `pair_table/pairs_20.csv` and `.jsonl` | all selected 20 reaction-enzyme pairs |
| `reaction_features/drfp/rxn2fp.pkl` | 5 reaction DRFP vectors |
| `reaction_features/reacting_center/reacting_center.pkl` | loader-compatible reaction-center tuple mapping |
| `reaction_features/reacting_center/reacting_center_rich_dict.pkl` | richer HPC-returned reacting-center metadata retained for audit |
| `reaction_features/molecule_conformation/` | `mol2id.csv` plus 17 required SDF files |
| `enzyme_features/gvp/gvp_protein_feature.pt` | 20 enzyme GVP graph features |
| `enzyme_features/esm_sequence/seq2feature.pkl` | 20 sequence-level ESM vectors |
| `enzyme_features/esm_pocket_node/esm_node_feature.pt` | 20 pocket-node ESM tensors aligned to GVP nodes |
| `enzyme_features/lucapcycle/lucapcycle_features_for_subset.npz` | M1, M2, and fusion LucaPCycle arrays for the same UIDs |
| `configs/` | original and proposed LucaPCycle-append subset configs |
| `AUDIT.md` and `MANIFEST.sha256` | source paths, shape checks, node alignment, file integrity |

Observed counts:

| Item | Count / shape |
|---|---:|
| total pairs | 20 |
| reaction groups | 5 |
| unique enzymes | 20 |
| train / valid / test rows | 12 / 4 / 4 |
| LucaPCycle M1 | `(20, 2560)` |
| LucaPCycle M2 | `(20, 1024)` |
| LucaPCycle fusion | `(20, 512)` |
| DRFP | 5 reactions, `(2048,)` each |
| GVP node alignment | 20 / 20 matched to pocket-node ESM rows |

Current status:

- `original-loader-ready` by file coverage and config-path validation;
- `lucapcycle-loader-pending` because the patched loader/model is not yet
  implemented;
- local structural smoke test passed;
- full PyTorch Geometric dataset-load / one-batch forward was not run locally
  because this environment lacks `torch`, `torch_geometric`, and `rdkit`.

## 10. Proposed GitHub Package Contents

Teacher instruction:

```text
Put this EnzymeCAGE integration deliverable into the same GitHub repository as
the LucaPCycle M1/M2/fusion feature result.
```

Repository:

```text
https://github.com/bgruiiii/lucapcycle-seqmatrix-enzyme-features.git
```

Local working copy:

```text
custom/github_upload/lucapcycle-seqmatrix-enzyme-features
```

Recommended final repository contents:

```text
README.md
lucapcycle_feature_export/
  README.md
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
original_enzymecage_integration/
  README.md
  docs/
    ORIGINAL_ENZYMECAGE_LUCAPCYCLE_TEACHER_REPORT_2026-06-29.md
    ENZYMECAGE_TRAINING_REPORT_EXECUTION_PLAN_2026-06-29.md
    ENZYMECAGE_INTEGRATION_PACKAGE_PLAN_2026-06-29.md
    HPC_20PAIR_COMPLETE_ENZYMECAGE_EXAMPLE_REQUEST_2026-06-29.md
  evidence/
    JOINED_OVERLAP5_AUDIT.md
    PACKAGE_STATUS_2026-06-29.md
    REPORT_COMPLETENESS_AUDIT_2026-06-29.md
  examples/
    joined_evidence_overlap5/
      joined_overlap5_metadata.csv
      joined_overlap5_vector_preview_first8.csv
      joined_overlap5_features.npz
      joined_overlap5_summary.json
      README.md
    enzymecage_20pair_complete/
      README.md
      AUDIT.md
      MANIFEST.sha256
      splits/
      pair_table/
      enzyme_features/
      reaction_features/
      configs/
      smoke_tests/
  code_appendix/
    original_enzymecage_training/
      root/train.py
      root/train_enzyme_encoder.py
      root/config.py
      enzymecage/model.py
      enzymecage/base.py
      enzymecage/baseline.py
      dataset/geometric.py
      dataset/baseline.py
      dataset/sharded_protein.py
      gvp/gvp_dataset.py
      config_train_pretrain/seed_42.yaml
      config_demo/train.yaml
  scripts/
    load_joined_overlap5_example.py
    smoke_test_enzymecage_20pair_complete.py
```

The preferred 20-pair example structure is:

```text
5 reaction groups x 4 candidate enzymes per reaction = 20 reaction-enzyme pairs
```

Each reaction group should include at least one positive and one negative
enzyme label. This makes the example easier for the teacher to understand as a
retrieval-style EnzymeCAGE input, and it makes valid/test per-reaction AUC
computable when possible.

The GitHub package should explain:

- project background;
- what data has been prepared;
- where full data lives;
- why large full feature files are not included;
- how the small real examples were produced;
- which examples are evidence-only and which are train-ready;
- what teacher decisions are still needed.

Current blocker before final assembly:

```text
The complete 20-pair EnzymeCAGE subset has not yet been returned from HPC or
converted locally. Until that exists and passes a smoke test, the repository
can include only joined-evidence examples plus an exact HPC request document.
```

## 11. Teacher Decision Points

Questions for teacher:

1. Which LucaPCycle feature should be the first primary feature: M1, M2, or
   `concat_pooled_vec`?
2. Should the first model use simple final-feature concatenation, or should we
   build a separate enzyme branch?
3. Should training start from scratch or use partial checkpoint initialization?
4. Which ablation list is required for acceptance?
5. Should the decision metric remain validation AUC, or should we also report
   reaction-to-enzyme ranking metrics?

## 12. Immediate Next Steps

1. Package this report with the full code appendix and joined examples.
2. Write an HPC preflight prompt for original-EnzymeCAGE + LucaPCycle join audit.
3. After teacher approval, implement the minimal loader/model change on a branch
   or separate custom patch.
4. Run only a smoke test first; do not start full training until smoke and join
   coverage pass.
