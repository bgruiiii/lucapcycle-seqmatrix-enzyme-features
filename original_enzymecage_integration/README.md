# Original EnzymeCAGE + LucaPCycle Integration

This folder contains the teacher-facing integration package for adding
LucaPCycle enzyme features to the original EnzymeCAGE training workflow.

The current target is original EnzymeCAGE. The archived `bio_vector` / R3
retrieval model is not the current training base.

## Contents

```text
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
  REPORT_COMPLETENESS_AUDIT_2026-06-29.md
examples/
  joined_evidence_overlap5/
  enzymecage_20pair_complete/
scripts/
  load_joined_overlap5_example.py
  smoke_test_enzymecage_20pair_complete.py
```

## Complete Now

- Teacher report draft covering original training logic, current data,
  LucaPCycle feature schema, source-code risks, integration design, ablations,
  and training strategy.
- Full original EnzymeCAGE training-code appendix for teacher inspection.
- Joined evidence examples showing 5 reaction-enzyme rows with DRFP and
  LucaPCycle M1/M2/fusion arrays.
- HPC-side request for a categorized 20-pair complete example.
- HPC-returned 20-pair complete example, unpacked under
  `examples/enzymecage_20pair_complete/`.
- Report completeness audit showing which requirements are covered and which
  validation boundaries remain.

## Complete 20-Pair Example

```text
examples/enzymecage_20pair_complete/
```

This folder now contains the unpacked HPC-returned 20-pair package. The
original archive checksum is kept for audit:

```text
enzymecage_20pair_complete_20260629.tar.gz.sha256
```

The returned package is organized by:

- `pair_table/`;
- `enzyme_features/`;
- `reaction_features/`;
- `splits/`;
- `configs/`.

Local structural smoke validation passed:

```text
split_counts={'train': 12, 'valid': 4, 'test': 4}
LucaPCycle shapes: M1 (20,2560), M2 (20,1024), fusion (20,512)
reacting_center_format=loader-compatible tuple
```

Full PyTorch Geometric forward validation was not run in this lightweight local
environment because `torch`, `torch_geometric`, and `rdkit` are not installed,
and the LucaPCycle-patched loader/model is still pending.

## Quick Checks

Load joined evidence:

```bash
python3 original_enzymecage_integration/scripts/load_joined_overlap5_example.py
```

Run the 20-pair structural smoke test:

```bash
python3 original_enzymecage_integration/scripts/smoke_test_enzymecage_20pair_complete.py
```

The second command should pass structural checks.
