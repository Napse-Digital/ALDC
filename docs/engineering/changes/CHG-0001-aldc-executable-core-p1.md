# CHG-0001 — Minimum executable ALDC domain core

**Record type:** bootstrap Change record (versioned documentation; not yet an ALDC runtime record)  
**Status:** merged in ALDC PR #10 — implementation integrated into main  
**Regime:** delivery  
**Project:** ALDC  
**Created from:** explicit maintainer request in ChatGPT session, 2026-12-17  
**Execution branch:** codex/aldc-executable-core-p1 (merged)  
**Risk:** R2 — lifecycle and authority semantics; implementation remains a local, dependency-free domain core.

## Intent

Turn the documented ALDC shared engineering domain into a small executable domain core that can represent and validate Projects, Changes, scope revisions, work units, execution attempts, artifacts, evidence, verifications and authority decisions.

This is the first bootstrap Change because the ALDC runtime cannot yet create its own formal Change records. This Markdown record preserves the Change-first discipline until the executable core can manage subsequent Changes.

## Scope revision 1 — frozen for this implementation

### Included

- A dependency-free Python domain package under the existing `aldc/core/` path.
- Immutable domain records and typed states for Project, Actor, Change, ScopeRevision, ChangeWorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification, RoleAssignment, AuthorityDecision and Approval.
- Pure domain commands for creating Changes, revising scope, adding work units, executing and retrying work, recording artifacts/evidence/verifications/decisions, and closing a Change under explicit evidence and approval conditions.
- Append-only event facts in the aggregate and immutable execution/decision history.
- Tests for normal paths, invalid transitions, scope mismatch, dependency cycles, failed retries, evidence provenance, stale verification and approval authority.

### Excluded

- Database, filesystem or remote persistence adapter.
- REST, MCP, CLI, UI or Desktop integration.
- Deep Agents, LangGraph, LangChain or LangSmith wiring.
- Full policy-bundle resolution, PolicyEvaluation, Obligations, GateEvaluation and Waiver runtime.
- NAF runtime or identity integration.
- Git operations, CI orchestration, deploy execution or production access.
- A move to the reserved `src/` layout.

## Work units

| ID | Result | State |
|---|---|---|
| WU-01 | Freeze the initial domain boundary and write behavioral tests first | done — tests committed before code |
| WU-02 | Implement immutable domain records and aggregate invariants | done — implementation committed |
| WU-03 | Implement scope, WorkUnit, execution and evidence commands | done — implementation committed |
| WU-04 | Implement verification, authority and approval commands | done — implementation committed and reviewed |
| WU-05 | Run CI, review the diff and update the handoff | done — 39-test GREEN CI; PR #10 merged into main |

## Acceptance criteria

1. A Project can own a Change; a Change is not an issue, branch or PR.
2. Every Change starts with ScopeRevision 1; later scope revisions are appended and prior revisions remain addressable.
3. Exploratory promotion creates a new delivery Change linked by `derived_from`; it does not mutate the source Change.
4. WorkUnit dependencies are confined to the same Change and form an acyclic graph.
5. Each execution attempt is a distinct record. A failed/indeterminate attempt remains preserved when a retry is created.
6. Artifacts and Evidence identify their Change and exact ScopeRevision. Evidence cannot point to another Change's artifact.
7. A satisfactory Verification requires evidence, and a Verification from an older ScopeRevision cannot satisfy the current one.
8. Only a human actor with an explicit, valid RoleAssignment can make an Approval/AuthorityDecision; an independent reviewer cannot be an author of the Change.
9. Delivery Change completion requires completed/cancelled WorkUnits, current satisfactory verification evidence and an accepted decision for the exact current scope. Exploratory Change can complete without a delivery artifact.
10. Invalid transitions, mismatched references and missing authority fail explicitly.
11. The core introduces no third-party runtime dependencies and does not claim durable persistence or external enforcement.
12. The repository's existing unittest CI passes after implementation.

## Test-first execution record

The production module was not added before its behavioral tests.

1. Tests-only commit: `231b3359ad78d0b98af5179f2e68814563e3943b`.
2. Initial RED: [run 64](https://github.com/Napse-Digital/ALDC/actions/runs/50196434582). The test module failed to import the intentionally absent `aldc.core`; the existing repository validator and previous tests passed.
3. Initial implementation commit: `531e26e94c350f3845f6655616ae9b872e9323f7`; first GREEN: [run 67](https://github.com/Napse-Digital/ALDC/actions/runs/50196836685).
4. Review-derived tests were committed before their fixes: `edae61b2623b9c0dd5f9454a9a9d873b9287fc82`; RED: [run 71](https://github.com/Napse-Digital/ALDC/actions/runs/50197148496). Three gaps were exposed: non-contiguous scope history, executor/recorder mismatch and completion from `planned`.
5. Corrections: `a8f66d40ab3902170bfcda9554fa7bb14b5bf9f8` and `9cc791d5a28736d65429ab1c554387b8219e402c`; GREEN: [run 73](https://github.com/Napse-Digital/ALDC/actions/runs/50197251779), 35 tests.
6. Scope lifecycle tests were committed before the corresponding fix: `03d0be186bda35d533e508821def5cc336a6bd0a`; RED: [run 76](https://github.com/Napse-Digital/ALDC/actions/runs/50197436644). It exposed completed WorkUnits remaining completed after a scope change and scope mutation during active execution.
7. Scope correction: `e753eb05bd7673f69a4e2ea669ae748f060876e4`; GREEN: [run 78](https://github.com/Napse-Digital/ALDC/actions/runs/50197515771), 37 tests.
8. Constructor/timestamp/execution-state tests were committed test-only: `e36d70baee60846429ea0eef3c6c5e3c694d13cc`; final GREEN: [run 80](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336), 39 tests.

## Internal review

**Specification review — pass for this bounded slice.** The Change-centered aggregate, scope history, WorkUnit DAG, execution attempts, exact scope references, evidence-backed verification, role-bound authority decisions and completion preconditions are represented and tested. Scope revision rejects active executions, invalidates previous verification currency and reopens previously executed/completed WorkUnits without deleting historical execution/evidence records.

**Engineering standards review — pass for this bounded slice.** The implementation uses Python standard-library types, immutable dataclasses, pure commands and the existing unittest CI. No database, framework, service, external dependency or second orchestration layer was introduced. Behavioral tests preceded implementation and later corrections followed additional RED/GREEN cycles.

**Security review — bounded pass with explicit residual risks.** Actor and RoleAssignment checks are domain assertions only. They are not authentication, secure authority provisioning, tamper-resistant audit storage or runtime authorization at an external side-effect boundary. The package must not yet be used to grant production or external-system permissions.

## Security and trust boundary

This core validates domain-level role assignments and scope binding. It does not authenticate actors, persist records securely, sign evidence or enforce authorization at a network/side-effect boundary. The caller must supply trusted actor/role facts. Events are append-only only within the in-memory aggregate value; there is no durable or tamper-resistant audit store, concurrency control or external policy engine in this slice. Until trusted identity, persistence/audit and enforcement adapters exist, this package is not sufficient to authorize external effects or production operations.

## Evidence and current decision

- Phase 0 context: `.napse/context/project-state.md`.
- Domain basis: `docs/domain/change-data-model.md`.
- Architecture basis: `docs/architecture/architecture.md` and ADR-0005.
- Architecture boundary: [ADR-0006](../../../docs/architecture/decisions/ADR-0006-initial-executable-domain-core.md).
- Test plan: `.napse/tasks/p1-executable-core.md`.
- Final GREEN CI: [run 80](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) — repository validator PASS; 39 tests PASS.
- Pull request: https://github.com/Napse-Digital/ALDC/pull/10 (merged 2026-12-18).
- Merge commit: `1cc593b338ba849f789bf2b98feb99d59ca9471b`.
- Final CI: [run 50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) — repository validator PASS; 39 tests PASS.

The merge state closes this implementation Change. The security and persistence limitations documented above remain; merge does not certify a production authorization boundary.
