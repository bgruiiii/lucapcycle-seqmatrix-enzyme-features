# EnzymeCAGE Training Report Execution Plan

Date: 2026-06-29

## 0. Current Target In Plain Language

We are not training immediately in this step.

The current target is to prepare a complete teacher-facing report that lets the
teacher understand and check:

1. how the original EnzymeCAGE training workflow works;
2. what data we already have, where it is, how large it is, and what has been
   verified;
3. what the new LucaPCycle enzyme feature data looks like;
4. how we propose to change EnzymeCAGE training parameters and training logic
   before launching the next original-EnzymeCAGE-based enzyme model run;
5. what GitHub-facing package should be produced for teacher / collaborator
   review, including project background, data status, analysis, and real data
   examples.

Important scope correction from the user:

- The current target is **not** to continue the later `bio_vector` / R3
  retrieval training line.
- `bio_vector` / R3 is now archived as a tool and may later be used as an
  enzyme first-screening model.
- The current report and design must focus on integrating LucaPCycle enzyme
  features into the **original EnzymeCAGE training workflow**.
- Do not mix the current goal with R3 again.

Boundary-confirmation rule from the user:

- If any boundary or result question appears, stop and confirm with the user
  before continuing.
- Examples:
  - what exactly the final uploaded GitHub/package result should contain;
  - whether a data example is only join evidence or is truly train-ready;
  - whether missing data must be fetched from HPC;
  - whether a proposed ablation is actually supported by code or needs code
    changes;
  - whether the teacher-facing final artifact is a report, package, runnable
    subset, code patch, or all of these.
- Do not infer or silently decide these boundaries.

The expected output artifact is a Markdown report, plus code appendices if the
main report becomes too long.

Wrong outputs for this phase:

- a prediction score CSV treated as enzyme features;
- an HPC training job launched before the teacher-facing design is written;
- a report with missing paths, missing sizes, or vague "to be filled" data
  inventory;
- a report that summarizes original training code but omits the actual code the
  teacher needs to inspect;
- a report that treats `bio_vector` / R3 as the current training objective.
- calling any example "train-ready" before it can actually be loaded by the
  original or patched original-EnzymeCAGE training loader.

## 1. Confirmed User Requirements

The report must cover five main blocks.

### Requirement 1: Original EnzymeCAGE Training Logic

Document the original EnzymeCAGE training pipeline in full, including complete
training code rather than shortened pseudo-code.

Files to include or append in full:

- `train.py`
- `train_enzyme_encoder.py`
- `enzymecage/model.py`
- `enzymecage/dataset/geometric.py`
- `enzymecage/dataset/baseline.py`
- `enzymecage/dataset/sharded_protein.py`
- `enzymecage/gvp/gvp_dataset.py`
- `config/train/pretrain/seed_42.yaml`
- `config/demo/train.yaml`

Do **not** include `bio_vector` / R3 training code as a current training base.
It can be mentioned only in a short archived-tool note:

- previous `bio_vector` / R3 work is frozen as a separate retrieval toolkit;
- it may later serve as an enzyme first-screening model;
- it is not the model line being redesigned in this report.

Key logic to explain:

- original EnzymeCAGE uses reaction features, molecule conformation, reaction
  center, GVP pocket structure, ESM node features, and ESM mean features;
- the root `train.py` is a binary reaction-enzyme pair classifier trained with
  `BCEWithLogitsLoss`;
- it saves every epoch checkpoint and selects `best_model.pth` by validation
  AUC;
- feature switches already exist in the original config:
  `use_structure`, `use_esm`, `use_drfp`, and `use_prods_info`;
- these switches make controlled GVP-only / ESM-only / combined-feature
  ablation design possible.

### Requirement 2: Current Data Inventory

List all available data with paths, sizes, row counts, feature shapes, and
status.

Known HPC paths to report and re-audit before any run:

- LucaPCycle full feature root:
  `/public/home/acfbwjsi7s/lucapcycle_seq_matrix_m1_m2_official_2026-06-26/features/gateF3_full195743_embeddings_20260628_195812`
- legacy HPC full-data workspace, path name contains `bio_vector` but data can
  still be used for EnzymeCAGE-side inventory:
  `/public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04`
- full training data directory:
  `/public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/data/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL`
- archived R3 output, record only as a frozen tool / evidence artifact, not as
  the current training base:
  `/public/home/acfbwjsi7s/bio_vector_full_run_2026-06-04/outputs/r3_ec4_balanced_stage3skip_2026-06-15`

Known local retained data to report:

- `custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01`
  - current local size observed: `1.3G`
- `custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01_MICROBE_LONG_PREF_ADDON`
  - current local size observed: `697M`
- `custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01_MICROBE_LONG_PREF_ADDON.tar.gz`
  - current local size observed: `34M`
- `custom/github_upload/reaction_enzyme_microbe_300_examples_2026-06-01`
  - current local size observed: `452M`
- `custom/github_upload/reaction_enzyme_microbe_300_examples_2026-06-01_FULL_WITH_ESMC.zip`
  - current local size observed: `436M`
- `custom/docs/bio_vector/sample20_lucapcycle_embeddings.npz`
  - current local size observed: `896K`
- `custom/docs/enzyme_feature_expansion/lucapcycle_seq_matrix_feature_delivery_package_20260629`
  - current local size observed: `1020K`

Known recorded full-run data stats:

- training examples: `145607`
- unique UniProt IDs in full training data: `107731`
- reaction DRFP shape: `(145607, 2048)`
- microbe feature rows: `145607`
- enzyme metadata rows: `145607`
- ESM-C loaded rows in prior full baseline: `145607 / 145607`
- cloud ESM-C ZIP export: `108` ZIPs, `164.13 GB`, `107731 / 107731` UIDs
- LucaPCycle full features: `195743` UIDs, `196` shards, `3.3G`

For the original EnzymeCAGE-focused report, the data inventory must separate:

- original EnzymeCAGE-required inputs:
  reaction pair tables, DRFP reaction features, molecule conformation,
  reacting centers, GVP pocket structure features, ESM sequence-level features,
  and ESM pocket-node features;
- our added LucaPCycle enzyme feature inputs:
  M1, M2, and fusion vectors;
- microbe-related data:
  already prepared and useful for later degradation microbe retrieval, but not
  the current original-EnzymeCAGE feature-integration target.

Important local absence to state clearly:

- the old local full `32G` no-ESM-C tar is not currently present locally;
- its checksum record remains at
  `custom/github_upload/reaction_enzyme_microbe_training_clean_2026-06-01_LOCAL_WITH_GVP_NO_ESMC.tar.sha256`;
- training should use the verified HPC extracted directory, after live
  preflight audit.

### Requirement 3: New LucaPCycle Enzyme Feature Structure

Use the uploaded package and local examples to describe the new enzyme feature
data.

Primary files:

- GitHub repository:
  `https://github.com/bgruiiii/lucapcycle-seqmatrix-enzyme-features`
- delivery package:
  `custom/docs/enzyme_feature_expansion/lucapcycle_seq_matrix_feature_delivery_package_20260629`
- schema:
  `custom/docs/enzyme_feature_expansion/lucapcycle_seq_matrix_feature_delivery_package_20260629/docs/FEATURE_SCHEMA.md`
- local sample20:
  `custom/docs/bio_vector/sample20_lucapcycle_embeddings.npz`
- local sample20 manifest:
  `custom/docs/bio_vector/sample20_lucapcycle_feature_manifest.csv`
- local sample20 audit:
  `custom/docs/bio_vector/sample20_lucapcycle_feature_audit.json`

Feature keys:

- `embedding_pooled_vec`: M1, shape `(N, 2560)`, float32
- `seq_pooled_vec`: M2, shape `(N, 1024)`, float32
- `concat_pooled_vec`: fusion feature, shape `(N, 512)`, float32

Default recommendation:

- propose `concat_pooled_vec` as the primary added enzyme feature because it is
  already the fused LucaPCycle representation and has lower dimension (`512`)
  than M1 (`2560`) or M2 (`1024`);
- present M1 and M2 as important ablation options, not as discarded features;
- explicitly state that the final choice of primary feature is for the teacher
  to decide;
- do not use `prob` or `label` as training features because they are audit /
  prediction fields.

### Requirement 4: Training Modification Recommendations

The report must answer:

- which original EnzymeCAGE parameters should be changed;
- whether to train from scratch or use transfer learning;
- how the new LucaPCycle feature should enter training;
- exactly which code locations would need to change;
- which apparently simple settings are not actually simple after reading the
  code;
- what pilot should run before full HPC training.

Initial recommendation to develop in the report:

1. Do not directly launch a blind full retrain with original parameters.
2. First build a data-join audit: existing `107731` training UniProt IDs against
   `195743` LucaPCycle UIDs.
3. Compare three feature-integration designs for original EnzymeCAGE:
   append LucaPCycle after the existing ESM/GVP enzyme representation, project
   LucaPCycle through a separate enzyme branch before fusion, or use gated
   fusion so the model can learn how much to trust each enzyme source.
4. Discuss both from-scratch training and transfer learning. My current
   technical preference is a transfer-learning pilot, but the final decision is
   for the teacher:
   - if the original checkpoint matches most layers, load compatible weights
     and initialize only new LucaPCycle projection / fusion parameters;
   - if the first MLP layer changes shape, load all compatible encoder weights
     and reinitialize the changed input/fusion layer;
   - first train the new LucaPCycle projection/fusion layer, then unfreeze
     selected original EnzymeCAGE layers if validation is stable.
5. Run ablations:
   - original EnzymeCAGE full enzyme setup: GVP + ESM;
   - GVP-only;
   - ESM-only;
   - LucaPCycle M1-only;
   - LucaPCycle M2-only;
   - LucaPCycle fusion / `concat_pooled_vec` only;
   - GVP + ESM + M1;
   - GVP + ESM + M2;
   - GVP + ESM + `concat_pooled_vec`;
   - optional all-feature variant if memory allows.
6. Use original-EnzymeCAGE-compatible validation artifacts:
   training / validation / test loss, AUC and ranking-style metrics if
   applicable, saved checkpoint, prediction table, join-coverage report, and
   feature-ablation comparison table.

### Requirement 4.5: Original Code Risk / Pitfall Audit

The report must include a code-based risk audit. This section exists because
small-looking requests can be blocked by hidden implementation details.

Known examples already found:

- "GVP-only" is not simply a YAML switch because the structure branch
  concatenates GVP output with ESM pocket-node features inside
  `EnzymeCAGE.forward`.
- `use_gradient_accumulation` appears in config but the main training loop does
  not use `get_accumulation_steps`.
- Transfer learning is not automatic if model dimensions change because
  `train.py` currently calls strict `model.load_state_dict(pretrain_model)`.
- Dataset loading silently filters rows to the intersection of training UIDs,
  GVP keys, and ESM pocket-node keys.
- ESM mean features are looked up by protein sequence, not by UniProt ID.
- Missing ESM mean features become zero vectors instead of failing, which can
  hide coverage problems.
- The original pretrain config points `test_path` to the validation CSV.
- `drop_last=True` in the train loader drops the final partial batch.
- Molecule feature loading catches exceptions and continues, so missing SDFs
  can become later failures unless audited first.

For every ablation or training strategy, the report must state whether it is:

```text
supported by existing config only
requires a small code change
requires a larger model/data-loader change
requires HPC data retrieval before it can be verified
```

### Requirement 5: GitHub-Facing Package

The final deliverable should include a GitHub package, separate from the large
HPC-only data, that demonstrates the work clearly.

The package should contain:

- project background and current goal;
- original EnzymeCAGE training overview;
- current data preparation status;
- exact data locations, counts, sizes, and coverage;
- LucaPCycle feature schema and feature-selection recommendation;
- integration design and parameter / transfer-learning analysis;
- full original EnzymeCAGE training-code appendix so the teacher can download
  and directly inspect how the original model is trained and which files /
  functions we propose to modify;
- real data examples, separated into two clearly labeled levels:
  - join-evidence examples;
  - train-ready examples.

Join-evidence examples may contain:

  - reaction identifier / reaction SMILES;
  - reaction feature preview or shape;
  - enzyme UniProt ID and sequence metadata;
  - original enzyme feature availability such as GVP / ESM status;
  - LucaPCycle M1, M2, and fusion vector preview / shape;
  - row-level join evidence showing the example belongs to the same
    reaction-enzyme training row.

Train-ready examples must be stricter. They must be directly loadable by the
original EnzymeCAGE training/data-loading logic or by the proposed patched
original-EnzymeCAGE logic. A train-ready example package must include:

- `train.csv`, `valid.csv`, and `test.csv` in original EnzymeCAGE table format;
- `rxn2fp.pkl` keyed by `CANO_RXN_SMILES`;
- `reacting_center.pkl` keyed by `CANO_RXN_SMILES`;
- `molecule_conformation/` containing `mol2id.csv` plus required SDF files;
- GVP protein feature file in original loader format, such as
  `gvp_protein_feature.pt` or the accepted sharded manifest wrapper;
- ESM mean feature file in original loader format, such as `seq2feature.pkl`;
- ESM pocket-node feature file in original loader format, such as
  `esm_node_feature.pt` or the accepted sharded manifest wrapper;
- LucaPCycle feature file or shard subset for the same UniProt IDs;
- a matching YAML config pointing only to files inside the example package;
- a smoke-test command that constructs the dataset and runs at least one
  forward pass.

Current status:

- `joined_overlap5` is a real joined evidence example, not a train-ready
  original-EnzymeCAGE example package.
- Local 300-example assets contain useful GVP `.npz`, ESM-C `.npy/.npz`, and
  reaction example files, but they are not yet in the exact
  `create_geometric_dataset` `pt/pkl` format required by original EnzymeCAGE.
- The HPC extraction step has returned a categorized 20-pair original-format
  subset under
  `original_enzymecage_integration/examples/enzymecage_20pair_complete/`.
- The 20-pair subset passed local structural validation, but full PyTorch
  Geometric dataset-load / one-batch forward still requires a proper runtime
  with `torch`, `torch_geometric`, and `rdkit`.

The package should not contain the full 3.3G LucaPCycle feature root or full
HPC training data. It should include small real sample files and clear pointers
to the full HPC paths.

## 2. Sources Already Read For This Plan

- `custom/docs/enzyme_feature_expansion/ENZYME_FEATURE_EXPANSION_NEXT_CHAT_HANDOFF_2026-06-25.md`
- `custom/docs/NEXT_CHAT_HANDOFF.md`
- `custom/docs/PROJECT_MEMORY.md`
- `custom/docs/DATABASE_PROGRESS.md`
- `custom/docs/DAILY_LOG_2026-06-29.md`
- `custom/docs/enzyme_feature_expansion/gateF3_FINAL_full_feature_return_FOR_LOCAL_AUDIT.md`
- `custom/docs/enzyme_feature_expansion/lucapcycle_seq_matrix_feature_delivery_package_20260629/docs/FEATURE_SCHEMA.md`
- `custom/docs/bio_vector/BIO_VECTOR_TRAIN_PATCH_AND_FULL_RUN_README_2026-06-05.md`
- `custom/docs/bio_vector/R3_RUN_PREFLIGHT_20260615.md`
- Note: `bio_vector` / R3 docs were read only to understand previous data and
  archived outputs. They are no longer the current training target.
- root EnzymeCAGE training code and configs listed in Requirement 1

## 3. Execution Checklist

### Step A: Freeze Report Scope

Status: completed

Actions:

- confirm that the report is the immediate deliverable;
- confirm that no new training should be launched before report review;
- keep Phase A focused on original-EnzymeCAGE-based enzyme feature integration;
- keep degradation route prediction and degradation microbe retrieval as later
  phases.
- keep `bio_vector` / R3 frozen as an archived first-screening tool, not as the
  current model base.

Verification:

- this plan file exists and is accepted as the task anchor.

### Step B: Original Training Logic Section

Status: completed

Actions:

- read all original training files completely;
- write a readable training-flow explanation;
- include full code blocks or appendices for all required files;
- include only a short warning note that `bio_vector` / R3 is archived and not
  the current training line.

Verification:

- report contains complete code references and no "omitted for brevity" code
  where the teacher needs inspection.

### Step C: Current Data Inventory Section

Status: completed

Actions:

- audit local file sizes with `du -sh`;
- count rows / examples / columns for local CSV, JSONL, NPZ, ZIP, and package
  files where present;
- list recorded HPC data stats from prior accepted reports;
- write a separate HPC preflight prompt that checks live HPC paths, counts,
  shapes, file types, and join coverage before any training.

Verification:

- every dataset row has path, size, status, and evidence source;
- missing local large assets are explicitly marked as absent locally, not left
  blank.

### Step D: LucaPCycle Feature Section

Status: completed

Actions:

- describe the GitHub package and feature schema;
- inspect sample20 NPZ keys, shapes, dtypes, and manifest columns;
- summarize full HPC Gate F3 audit;
- explain why `concat_pooled_vec` is the recommended default;
- explicitly warn that `prob` and `label` are not training features.

Verification:

- report states feature shapes and training-use policy clearly enough for a
  non-programmer to distinguish feature matrices from prediction scores.

### Step E: Integration Design Section

Status: completed

Actions:

- map new feature insertion points in root EnzymeCAGE:
  - config: add LucaPCycle feature path and feature key;
  - dataset: load feature shards/dictionary and attach per-UID tensor;
  - dataloader/follow_batch: ensure batch carries enzyme-level feature;
  - model init: add `use_lucapcycle` / `lucapcycle_dim`;
  - model forward: append projected LucaPCycle feature or concatenate it into
    enzyme representation;
  - MLP input dimension: update based on fusion strategy.
- compare simple concatenation, separate projection branch, and gated fusion.
- define how original config switches can produce controlled experiments:
  GVP-only, ESM-only, GVP+ESM, M1-only, M2-only, fusion-only, and combined
  variants.
- for each experiment, mark whether it is config-only or requires code changes.

Verification:

- report includes exact files/functions that must change before coding begins.

### Step E2: Code Pitfall Audit Section

Status: completed

Actions:

- read `train.py`, `enzymecage/model.py`,
  `enzymecage/dataset/geometric.py`, `enzymecage/base.py`,
  `enzymecage/baseline.py`, and configs with line references;
- list hidden coupling, silent filtering, strict checkpoint loading, unused
  config options, and data-format assumptions;
- translate every pitfall into a teacher-facing implication.

Verification:

- no ablation or training recommendation is described as easy unless the code
  path actually supports it.

### Step F: Parameter And Training Strategy Recommendation

Status: completed

Actions:

- compare original EnzymeCAGE baseline parameters and possible modified
  settings;
- explain both options: from-scratch training and transfer learning;
- state my current recommendation as a cautious proposal, not a final decision:
  start with transfer-learning or partial-weight initialization if checkpoint
  compatibility allows, otherwise run a small from-scratch pilot before full
  training;
- propose conservative parameter changes:
  - smaller learning rate for pretrained layers;
  - larger or separate learning rate for new LucaPCycle projection layer;
  - weight decay and dropout tuning;
  - gradient accumulation if memory limits batch size;
  - validation by AUC / ranking-style retrieval metrics where applicable;
  - early stopping / checkpoint selection by validation metric;
  - repeated seeds for the teacher-selected final comparison.
- define pilot sizes:
  - 300-example smoke;
  - 1k/5k or one-shard pilot;
  - full 145607 training only after join and memory checks pass.

Verification:

- teacher can choose between from-scratch, transfer-learning, and ablation plan
  with visible tradeoffs.

### Step G: Final Teacher Report Assembly

Status: completed for current teacher-review draft

Actions:

- assemble the report under `custom/docs/enzyme_feature_expansion/`;
- add code appendices if the full code makes the main report too long;
- add an executive summary, data table, model-change table, and recommended
  next HPC preflight;
- update project logs after the report is produced.

Verification:

- final report is self-contained enough for teacher review without needing to
  search the whole repository.

### Step H: GitHub Package Assembly

Status: assembled; HPC 20-pair example returned and locally smoke-checked

Actions:

- assemble the EnzymeCAGE integration deliverable inside the existing
  LucaPCycle feature repository, under:
  `custom/github_upload/lucapcycle-seqmatrix-enzyme-features/original_enzymecage_integration`;
- keep the completed M1/M2/fusion export under:
  `custom/github_upload/lucapcycle-seqmatrix-enzyme-features/lucapcycle_feature_export`;
- keep the remote target as:
  `https://github.com/bgruiiii/lucapcycle-seqmatrix-enzyme-features.git`;
- include the final teacher report, feature schema, example manifests, and the
  full original EnzymeCAGE training-code appendix;
- select a few joined reaction-enzyme examples that have reaction features,
  original enzyme feature status, and LucaPCycle M1/M2/fusion features as
  join-evidence examples;
- build or request a separate complete 20-pair example subset, organized by
  `pair_table/`, `enzyme_features/`, `reaction_features/`, `splits/`, and
  `configs/`, that can actually be loaded by the original or patched
  original-EnzymeCAGE training path;
- include scripts or notebooks that load the examples and print shapes / small
  vector previews;
- include a README explaining full-data HPC paths and why large files are not
  committed.

Verification:

- package can be inspected locally without needing full HPC data;
- top-level README clearly separates `lucapcycle_feature_export/` from
  `original_enzymecage_integration/`;
- every join-evidence example has traceable IDs and feature-shape evidence;
- the complete 20-pair example is verified by an actual dataset-load /
  one-batch smoke test, or is explicitly marked as pending with an exact HPC
  retrieval list.

### Step I: Complete 20-Pair Example Retrieval Or Conversion

Status: returned from HPC; locally smoke-checked at the structural level

Actions:

- requested and received a small original-format subset from HPC;
- prefer a retrieval-style subset:
  - 5 reaction groups;
  - 4 candidate enzymes per reaction;
  - at least one positive and one negative label per reaction;
  - all rows must have GVP, sequence-level ESM, pocket-node ESM, reaction
    DRFP, reacting center, molecule conformation, and LucaPCycle M1/M2/fusion;
- request used the categorized 20-pair structure described in
  `custom/github_upload/lucapcycle-seqmatrix-enzyme-features/original_enzymecage_integration/docs/HPC_20PAIR_COMPLETE_ENZYMECAGE_EXAMPLE_REQUEST_2026-06-29.md`;
- unpacked the returned package under
  `custom/github_upload/lucapcycle-seqmatrix-enzyme-features/original_enzymecage_integration/examples/enzymecage_20pair_complete/`;
- normalized `reaction_features/reacting_center/reacting_center.pkl` into the
  original loader-compatible tuple format and preserved the rich returned file
  as `reacting_center_rich_dict.pkl`;
- wrote config files that point to the categorized subset;
- ran local structural smoke validation.

Verification:

- pair table, splits, config paths, LucaPCycle shapes, reacting-center format,
  and manifest were checked locally;
- full PyTorch Geometric dataset-load / one-batch forward was not run locally
  because this environment lacks `torch`, `torch_geometric`, and `rdkit`;
- LucaPCycle-patched loader/model validation remains pending until code changes
  are implemented.

## 4. Open Questions To Confirm With User Or Teacher

1. Should the teacher require the first implementation to modify only the
   original EnzymeCAGE final MLP input, or is a new parallel LucaPCycle enzyme
   branch acceptable?
2. Which LucaPCycle representation should be the teacher-approved primary
   feature: M1, M2, or `concat_pooled_vec`? Current technical recommendation:
   start with `concat_pooled_vec`, but report M1/M2 ablation options.
3. Does the teacher prefer from-scratch training or transfer learning from an
   original EnzymeCAGE checkpoint? Current technical recommendation: try
   transfer-learning / partial initialization first if compatible, but present
   both routes.
4. Which validation metric should decide the teacher-facing model: original
   validation AUC only, or AUC plus reaction-to-enzyme ranking metrics?

## 5. Immediate Next Action

Current immediate next action:

1. final-review the GitHub package for stale paths and obsolete status text;
2. keep the 20-pair example marked as structurally validated, not full-forward
   validated;
3. after teacher review, implement the patched LucaPCycle loader/model and run
   the full original/PyG one-batch smoke test in a proper EnzymeCAGE runtime.
