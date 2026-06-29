# EnzymeCAGE Integration Package Plan

Date: 2026-06-29

## Purpose

This repository now has two clear modules:

```text
lucapcycle_feature_export/
original_enzymecage_integration/
```

The first module preserves the completed LucaPCycle M1/M2/fusion feature
export. The second module contains the teacher-facing plan for integrating
those features into the original EnzymeCAGE training workflow.

The current EnzymeCAGE integration target is **not** the archived `bio_vector`
/ R3 retrieval model. R3 can remain a future first-screening tool, but it is
not the current model base.

## Final Repository Layout

```text
lucapcycle-seqmatrix-enzyme-features/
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
    code_appendix/
      original_enzymecage_training/
    evidence/
      JOINED_OVERLAP5_AUDIT.md
      PACKAGE_STATUS_2026-06-29.md
    examples/
      joined_evidence_overlap5/
      enzymecage_20pair_complete/
    scripts/
      load_joined_overlap5_example.py
      smoke_test_enzymecage_20pair_complete.py
```

## Current Status

Complete now:

| Item | Location |
|---|---|
| LucaPCycle feature schema | `lucapcycle_feature_export/docs/FEATURE_SCHEMA.md` |
| LucaPCycle teacher report | `lucapcycle_feature_export/docs/TEACHER_REPORT.md` |
| LucaPCycle sample20 features | `lucapcycle_feature_export/examples/data/` |
| LucaPCycle full audit evidence | `lucapcycle_feature_export/evidence/` |
| EnzymeCAGE teacher report | `original_enzymecage_integration/docs/ORIGINAL_ENZYMECAGE_LUCAPCYCLE_TEACHER_REPORT_2026-06-29.md` |
| Original EnzymeCAGE code appendix | `original_enzymecage_integration/code_appendix/original_enzymecage_training/` |
| Joined evidence examples | `original_enzymecage_integration/examples/joined_evidence_overlap5/` |
| HPC 20-pair request | `original_enzymecage_integration/docs/HPC_20PAIR_COMPLETE_ENZYMECAGE_EXAMPLE_REQUEST_2026-06-29.md` |

Pending HPC return:

```text
original_enzymecage_integration/examples/enzymecage_20pair_complete/
```

The current `joined_evidence_overlap5` files are evidence-only, not
train-ready. The complete 20-pair example must include all original EnzymeCAGE
input modalities and pass a loader / one-batch smoke test before it is called
train-ready.

## Recommended Assembly Order After HPC Return

1. Unpack `enzymecage_20pair_complete_20260629.tar.gz` into
   `original_enzymecage_integration/examples/enzymecage_20pair_complete/`.
2. Verify the returned `AUDIT.md` and `MANIFEST.sha256`.
3. Run:

   ```bash
   python3 original_enzymecage_integration/scripts/smoke_test_enzymecage_20pair_complete.py
   ```

4. If the patched LucaPCycle loader exists, run the one-batch forward smoke
   test and append the result to the example `AUDIT.md`.
5. Update the root README status from pending to returned / smoke-tested.

## Boundary Rule

Do not label any EnzymeCAGE example as train-ready until it includes all files
expected by `create_geometric_dataset` and passes at least a dataset-load /
one-batch smoke test.

