# ALDC session checkpoint

**Updated:** 2026-12-17 (America/Sao_Paulo)  
**Initiative:** NAPSE Foundation Reconstruction  
**Repository:** https://github.com/Napse-Digital/ALDC  
**Working branch:** codex/aldc-executable-core-p1  
**Current phase:** P1 — minimum executable ALDC domain core  
**Status:** implementation committed; GREEN CI and independent review pending  
**Active Change:** CHG-0001

## Baseline

Phase 0 was merged into main. The issue tracker remains unconfigured. CHG-0001 is the bootstrap Change record for this first executable slice; it is stored as Markdown because the ALDC runtime cannot yet persist formal Change records.

## P1 objective

Implement a small, deterministic, dependency-free domain core under aldc/core/ for Project, Change, ScopeRevision, WorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification and Approval/AuthorityDecision.

Exact scope, exclusions, acceptance criteria and risk boundary: [CHG-0001](changes/CHG-0001-aldc-executable-core-p1.md).

## Test-first evidence

- Tests-only commit: 231b3359ad78d0b98af5179f2e68814563e3943b.
- RED CI run: https://github.com/Napse-Digital/ALDC/actions/runs/50196434582.
- The existing library validator passed and the 12 pre-existing unit tests passed; discovery of the new domain test module failed with ModuleNotFoundError: aldc.core. This was the expected missing-implementation failure before production code existed.
- Production implementation commit: 531e26e94c350f3845f6655616ae9b872e9323f7.
- The GREEN CI run for the implementation commit has not yet been recorded.

Test fixture correction commit: 4e039159461212cd42c0f2781acf2db1f01a95f6 (helper now reuses an existing WorkUnit rather than duplicating it). The corrected test commit is included in the current branch head.

Additional review tests committed before their implementation: edae61b2623b9c0dd5f9454a9a9d873b9287fc82. They currently target executor attribution, allowed Change completion state, and contiguous ScopeRevision history; their RED run is being captured before the next implementation correction.

Latest review-driven TDD cycle: tests-only commit edae61b2623b9c0dd5f9454a9a9d873b9287fc82; RED run https://github.com/Napse-Digital/ALDC/actions/runs/50197148496 reported the three expected invariant failures. Corrections were then committed in a8f66d40ab3902170bfcda9554fa7bb14b5bf9f8 (contiguous ScopeRevision history) and 9cc791d5a28736d65429ab1c554387b8219e402c (verification executor attribution and valid running-state completion/execution).

Post-RED implementation corrections are now on the branch: a8f66d40ab3902170bfcda9554fa7bb14b5bf9f8 and 9cc791d5a28736d65429ab1c554387b8219e402c. The next CI execution must include these commits before this Change can be marked verified.

Additional scope-lifecycle tests were committed separately before implementation: 03d0be186bda35d533e508821def5cc336a6bd0a. They require completed WorkUnits to reopen on a new ScopeRevision and prevent scope mutation while an EngineeringExecution is running. RED evidence for these cases is pending.

Scope lifecycle correction committed: e753eb05bd7673f69a4e2ea669ae748f060876e4. It prevents scope edits during active execution, reopens prior executed/completed WorkUnits on a new ScopeRevision, preserves historical executions/evidence, and records WorkUnit reopening events. A current-head GREEN run is pending.

Latest complete GREEN before the final test-only assertion commit: https://github.com/Napse-Digital/ALDC/actions/runs/50197547939 (validator PASS; 37 tests PASS). Additional constructor/time/execution-state tests were then committed test-only as e36d70baee60846429ea0eef3c6c5e3c694d13cc; CI for that test-only commit is pending.

## Current handoff

- Work item: [P1 core](tasks/p1-executable-core.md)
- Architecture decision: [ADR-0006](../../docs/architecture/decisions/ADR-0006-initial-executable-domain-core.md)
- PR: https://github.com/Napse-Digital/ALDC/pull/10 (draft; not merged).
- Next evidence required: current-head CI, specification/standards review, security boundary review, and maintainer acceptance.
