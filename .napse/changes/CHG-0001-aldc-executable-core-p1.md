# CHG-0001 — Minimum executable ALDC domain core

**Record type:** bootstrap Change record (versioned documentation; not yet an ALDC runtime record)  
**Status:** running — implementation committed; verification and human acceptance pending  
**Regime:** delivery  
**Project:** ALDC  
**Created from:** explicit maintainer request in ChatGPT session, 2026-12-17  
**Execution branch:** codex/aldc-executable-core-p1  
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
| WU-04 | Implement verification, authority and approval commands | done — implementation committed; CI/review pending |
| WU-05 | Run CI, review the diff and update the handoff | in_progress |

## Acceptance criteria

1. A Project can own a Change; a Change is not an issue, branch or PR.
2. Every Change starts with ScopeRevision 1; later scope revisions are appended and prior revisions remain addressable.
3. Exploratory promotion creates a new delivery Change linked by `derived_from`; it does not mutate the source Change.
4. WorkUnit dependencies are confined to the same Change and form an acyclic graph.
5. Each execution attempt is a distinct record. A failed/indeterminate attempt remains preserved when a retry is created.
6. Artifacts and Evidence identify their Change and exact ScopeRevision. Evidence cannot point to another Change's artifact.
7. A satisfactory Verification requires evidence, and a Verification from an older ScopeRevision cannot satisfy the current one.
8. Only a human actor with an explicit, valid RoleAssignment can make an Approval/AuthorityDecision; an independent reviewer cannot be an author of the Change.
9. Delivery Change completion requires completed/cancelled WorkUnits, current satisfactory verification evidence and an accepted decision for the exact current scope. Exploratory Change can be completed without a delivery artifact.
10. Invalid transitions, mismatched references and missing authority fail explicitly.
11. The core introduces no third-party runtime dependencies and does not claim durable persistence or external enforcement.
12. The repository's existing unittest CI passes after implementation.

## Test-first plan

- Commit the behavioral tests without the implementation.
- Run the existing GitHub Actions unittest job and capture the expected RED failure (missing domain module).
- Implement only the behavior represented by the failing tests.
- Run the same CI suite again and require GREEN.
- Review spec adherence and standards in separate passes; do not merge or release in this Change.

## Security and trust boundary

This core validates domain-level role assignments and scope binding. It does not authenticate actors, persist records securely, sign evidence or enforce authorization at a network/side-effect boundary. The caller must supply trusted actor/role facts. Until a trusted identity adapter and persistent audit store exist, this package is not sufficient to authorize external effects or production operations.

## Evidence and current decision

- Phase 0 context: `.napse/context/project-state.md`.
- Domain basis: `docs/domain/change-data-model.md`.
- Architecture basis: `docs/architecture/architecture.md` and ADR-0005.
- Test plan: `.napse/tasks/p1-executable-core.md`.
- Tests-only commit: 231b3359ad78d0b98af5179f2e68814563e3943b.
- RED CI run: https://github.com/Napse-Digital/ALDC/actions/runs/50196434582. Validator and previous tests passed; new tests failed to import the intentionally absent aldc.core module.
- Production implementation commit: 531e26e94c350f3845f6655616ae9b872e9323f7.
- GREEN CI and independent review results: pending; do not infer success from the RED run.

No self-approval is recorded. Final acceptance remains pending maintainer review of the exact diff.
