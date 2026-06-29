# EnzymeCAGE Integration Package Status

Date: 2026-06-29

## Complete Now

- LucaPCycle M1/M2/fusion feature schema and sample20 examples.
- Full LucaPCycle feature audit evidence for 195,743 UIDs.
- Original EnzymeCAGE + LucaPCycle teacher report draft.
- EnzymeCAGE training report execution plan.
- Original EnzymeCAGE training-code appendix.
- Joined evidence examples for 5 reaction-enzyme rows.
- HPC request for a categorized 20-pair complete EnzymeCAGE example.
- HPC-returned 20-pair complete example unpacked under
  `original_enzymecage_integration/examples/enzymecage_20pair_complete/`.
- Report completeness audit.

## 20-Pair Complete Example

```text
original_enzymecage_integration/examples/enzymecage_20pair_complete/
```

Returned archive checksum retained for audit:

```text
enzymecage_20pair_complete_20260629.tar.gz.sha256
```

The unpacked returned example is organized by:

- `pair_table/`;
- `enzyme_features/`;
- `reaction_features/`;
- `splits/`;
- `configs/`.

Current local status:

```text
returned=true
sha256_verified=true
structural_smoke_test=PASS
original_loader_file_coverage=PASS
lucapcycle_loader_pending=true
full_pyg_forward_not_run_locally=true
```

## Boundary

The existing `joined_evidence_overlap5` folder is real evidence, but not
train-ready. The `enzymecage_20pair_complete` folder now contains all requested
files and passed local structural validation. Full model-forward validation
still requires the full EnzymeCAGE runtime and the patched LucaPCycle
loader/model.
