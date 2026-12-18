# CHG-0003 — Project-scoped agent version transition control

- **Status:** in_progress
- **Priority:** high
- **Owners:** ALDC lifecycle + NAF runtime
- **Parent initiative:** NAPSE Foundation Reconstruction
- **Repositories:** Napse-Digital/ALDC and Napse-Digital/napse-agent-framework
- **Opened:** 2026-12-18

## Outcome

Make project-specific agent version updates and rollback explicit, approval-gated and safe for in-flight executions, without duplicating GitHub as the source of truth for versioned agent specifications.

## Confirmed decisions represented

- Each project agent instance has its own NAF-issued technical identity.
- One active version per project agent at a time; NAF updates do not propagate automatically to projects.
- Project Git is the source of truth for versioned specifications; ALDC stores the latest current/approved semantic specification_version plus immutable Git reference only. Semantic labels are not artifact identities.
- Both update and rollback require formal human approval; author and approver may be the same person.
- Beginning a transition blocks new executions and requests immediate interruption of all executions running against the source version.
- Target activation requires a valid NAF quiescence receipt and formal ALDC approval.
- ALDC records interruption cause (update or rollback) and checkpoint references, not a complete version/approval/rollback history.
- Rollback resumes checkpoints only when their exact original specification version is active again.
- External effects already completed remain completed; no automatic compensation. Unresolved effects must be reconciled by NAF before resumption.

## Scope

### ALDC
- Project-scoped agent registration and immutable Git version references.
- Single in-flight version transition state, execution-admission gate, quiescence validation, formal approval and activation.
- Interruption records carrying exact checkpoint descriptors, cause and transition attribution.
- Activation returns only unresumed checkpoints for the exact version being restored.
- Quiescence checkpoints and resume receipts are checked against agent, tenant, execution, semantic specification_version, immutable Git reference, checkpoint and activation transition.
- A new transition is blocked while checkpoints of the current version remain pending resumption.
- Pure domain core remains independent of NAF SDK/HTTP dependencies.

### NAF
- Framework-neutral interruption/checkpoint/resume contracts and repository/control ports.
- Execution status distinguishes interruption from cancellation.
- Runtime adapter conformance must prove interruption, quiescence, checkpoint durability, external-effect reconciliation and exact-version resume.

## Non-goals

- Cross-version checkpoint migration.
- A second central artifact repository in NAF.
- Full historical version/approval/rollback history in ALDC.
- Automatic compensation of already-completed external effects.
- Claiming production execution control from domain types or protocols alone.

## Acceptance criteria

- [x] Project-scoped identity and Git-backed version reference implemented in ALDC (PR #17 merged).
- [x] NAF interruption/resume contract types, ports and ADR-0010 added (PR #16 Draft; CI evidence available).
- [x] ALDC transition model and tests written before implementation.
- [x] ALDC requires quiescence before approval and approval before activation.
- [x] ALDC keeps current version unchanged until activation and blocks admission during transition.
- [x] ALDC records the interruption cause and preserves the full opaque checkpoint descriptor.
- [x] Rollback selects only unresumed checkpoints for the restored exact version.
- [x] ALDC validates semantic specification_version and immutable Git version_ref independently on quiescence and resume receipts.
- [x] ALDC domain CI passes with the dual semantic/immutable version binding tests (80 tests, 1 manual cross-repository integration skipped).
- [x] ALDC strict outbound receipt mapping is implemented for NAF quiescence and resume receipts, with trusted expected agent/tenant/semantic version/immutable Git ref/transition context.
- [x] A cross-repository contract test now constructs actual NAF receipt value objects, serializes them and maps them into ALDC domain values. The manually triggered workflow runs both this contract test and the existing ASGI HTTP integration when NAF is checked out at the matching branch.
- [ ] Execute the manual cross-repository workflow against NAF branch `feat/version-transition-execution-control`; it requires the repository's read-only `NAF_REPOSITORY_READ_TOKEN` secret.
- [ ] A concrete NAF runtime adapter proves immediate interruption and durable checkpoint/resume behavior. Until then, runtime control remains a contract, not a working execution service.
- [ ] Production persistence, deployment and runtime conformance are separately reviewed and accepted.

## Current evidence

- ALDC PR #18: https://github.com/Napse-Digital/ALDC/pull/18 (Draft, not merged).
- ALDC tests-only RED: [50354720947](https://github.com/Napse-Digital/ALDC/actions/runs/50354720947), failed because the transition domain API did not exist; 63 tests were discovered and one cross-repository test was skipped.
- ALDC intermediate GREEN: [50355531135](https://github.com/Napse-Digital/ALDC/actions/runs/50355531135), 76 tests passed and one integration test was skipped. Subsequent tenant-binding coverage exposed a missing check in the resume receipt validator; it was corrected.
- Latest pre-dual-version ALDC branch CI: [50355989655](https://github.com/Napse-Digital/ALDC/actions/runs/50355989655), 78 tests passed, one cross-repository integration test skipped. The dual-version follow-up is under verification.
- NAF PR #16: https://github.com/Napse-Digital/napse-agent-framework/pull/16 (Draft, not merged).
- NAF tests-first RED: [50353686056](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50353686056), missing execution-control module; 217 existing tests passed.
- NAF original contract GREEN: [50353939369](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50353939369), 229 tests passed. Dual semantic/immutable version binding follow-up: [50356762521](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50356762521), **231 tests passed** and OpenAPI YAML validation passed.
- NAF PR #16 latest dual-version contract CI: [50356762521](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50356762521), **231 tests passed** and OpenAPI YAML validation passed. NAF still provides contracts/ports/documentation only; no generic worker, FastAPI interruption/resume endpoints or durable checkpoint storage.

## Residual risks and blockers

- NAF/runtime support is still abstract. ALDC must fail closed until a concrete adapter can produce a valid quiescence receipt and later resume the exact checkpoint.
- The existing ALDC→NAF HTTP adapter does not yet expose execution interruption/resume operations. No endpoint is assumed before it exists in NAF's public contract.
- The standalone ALDC CI skips the cross-repository NAF integration test; a combined-checkout run against the matching NAF branch is still required.
