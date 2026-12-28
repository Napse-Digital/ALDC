> Archived from `.napse/tasks/` on 2026-12-28. Historical execution/acceptance record; not a canonical ALDC Change or WorkUnit. The normative Change definition and current roadmap remain under `docs/engineering/`.

# CHG-0003 — Project-scoped agent version transition control

- **Status:** partially complete — domain lifecycle merged; runtime conformance pending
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
- [x] NAF interruption/resume contract types, ports and ADR-0010 merged (PR #16, merge commit `debdc90782f13ddebfea4a9ab9d4c97cd1d3b8ef`).
- [x] ALDC transition model and tests written before implementation.
- [x] ALDC requires quiescence before approval and approval before activation.
- [x] ALDC keeps current version unchanged until activation and blocks admission during transition.
- [x] ALDC records the interruption cause and preserves the full opaque checkpoint descriptor.
- [x] Rollback selects only unresumed checkpoints for the restored exact version.
- [x] ALDC validates semantic specification_version and immutable Git version_ref independently on quiescence and resume receipts.
- [x] ALDC domain CI passes with the dual semantic/immutable version binding and strict receipt-mapping tests (91 tests passed; 3 cross-repository integration tests skipped in standalone CI).
- [x] ALDC strict outbound receipt mapping is implemented for NAF quiescence and resume receipts, with trusted expected agent/tenant/semantic version/immutable Git ref/transition context.
- [x] A cross-repository contract test constructs actual NAF receipt value objects, serializes them and maps them into ALDC domain values. The manual workflow runs both this contract test and the existing ASGI HTTP integration against a selected NAF ref.
- [ ] Execute the updated manual cross-repository workflow against NAF `main`. The read-only `NAF_REPOSITORY_READ_TOKEN` secret was previously confirmed usable in workflow 50335348975; the updated combined test itself has not yet been dispatched.
- [ ] A concrete NAF runtime adapter proves immediate interruption, durable snapshot storage and exact-version checkpoint/resume behavior. The SQLite metadata repository merged in NAF PR #20 does not satisfy this criterion.
- [ ] Production persistence, deployment and runtime conformance are separately reviewed and accepted.

## Current evidence

- ALDC PR #18 merged as `a6072754d53bb9bd716f826b25a86a0e0548a5c4`.
- ALDC tests-only RED: [50354720947](https://github.com/Napse-Digital/ALDC/actions/runs/50354720947), failed because the transition domain API did not exist; 63 tests were discovered and one cross-repository test was skipped.
- ALDC intermediate GREEN: [50355531135](https://github.com/Napse-Digital/ALDC/actions/runs/50355531135), 76 tests passed and one integration test was skipped. Subsequent tenant-binding coverage exposed a missing check in the resume receipt validator; it was corrected.
- Latest pre-dual-version ALDC branch CI: [50355989655](https://github.com/Napse-Digital/ALDC/actions/runs/50355989655), 78 tests passed, one cross-repository integration test skipped. The dual-version follow-up is under verification.
- NAF PR #16 merged as `debdc90782f13ddebfea4a9ab9d4c97cd1d3b8ef`.
- NAF tests-first RED: [50353686056](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50353686056), missing execution-control module; 217 existing tests passed.
- NAF original contract GREEN: [50353939369](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50353939369), 229 tests passed. Dual semantic/immutable version binding follow-up: [50356762521](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50356762521), **231 tests passed** and OpenAPI YAML validation passed.
- NAF PR #16's final contract CI: [50358291499](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50358291499), **237 tests passed** and OpenAPI YAML validation passed. NAF PR #20 now provides SQLite checkpoint metadata persistence; no generic worker, FastAPI interruption/resume endpoints or durable provider snapshot store exists.

## Residual risks and blockers

- NAF/runtime support is still abstract. ALDC must fail closed until a concrete adapter can produce a valid quiescence receipt and later resume the exact checkpoint.
- The existing ALDC→NAF HTTP adapter does not yet expose execution interruption/resume operations. No endpoint is assumed before it exists in NAF's public contract.
- The standalone ALDC CI skips the cross-repository NAF integration test; a combined-checkout run against the matching NAF branch is still required.


## Reconciliation after merge — 2026-12-18

- ALDC PR #18 is merged into main as `a6072754d53bb9bd716f826b25a86a0e0548a5c4`; NAF PR #16 is merged as `debdc90782f13ddebfea4a9ab9d4c97cd1d3b8ef`.
- NAF PR #20 merged to main as `b2d6255223cc7de3ffbbe1ef878ae3e052317dbb`; it adds SQLite metadata and one-time resume markers only. Original divergent PR #17 was closed as superseded. Snapshot bytes and actual runtime interruption/resumption remain outside scope.
- ALDC's combined manual workflow has been updated to execute both the actual NAF ASGI integration and the cross-repository receipt mapping tests. The updated workflow still needs a manual run against NAF main.
- Runtime adapter conformance and production persistence/deployment/security acceptance remain open. No production execution control is claimed.


## NAF SQLite checkpoint repository reconciliation (2026-12-18)

- NAF PR #20 merged to `main` as `b2d6255223cc7de3ffbbe1ef878ae3e052317dbb`: https://github.com/Napse-Digital/napse-agent-framework/pull/20.
- NAF PR #17 was closed as superseded, not merged: https://github.com/Napse-Digital/napse-agent-framework/pull/17.
- Rebased PR CI [50387856991](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50387856991) and post-merge NAF `main` CI [50387962756](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50387962756) both passed 259 tests and OpenAPI YAML validation.
- The repository persists metadata and one-time resume markers only. It does not provide runtime snapshot bytes, actual interruption, or runtime restoration.


## Current cross-repository verification status (2026-12-18)

- ALDC implementation PR #18 is merged to `main` as `a6072754d53bb9bd716f826b25a86a0e0548a5c4`; this is no longer draft work.
- NAF transition contract, conformance criteria, capability preflight and SQLite checkpoint metadata repository are merged in NAF PRs #16, #18, #19 and #20 respectively.
- NAF main CI after PR #20 [50387962756](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50387962756) and subsequent docs CI [50388102736](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50388102736) passed 259 tests and OpenAPI validation.
- ALDC standalone main CI [50388209578](https://github.com/Napse-Digital/ALDC/actions/runs/50388209578) passed 91 tests; 3 cross-repository tests skipped as expected without NAF installed.
- The updated manual combined workflow, which now includes both ASGI integration and receipt-contract serialization/mapping, remains pending against NAF `main`. The older successful workflow [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975) does not cover the newer CHG-0003 transition contracts.
- No concrete runtime adapter or worker has proven live interruption, durable snapshot bytes, effect reconciliation and exact-version resume. SQLite currently stores checkpoint metadata and one-time resume markers only.
- Runtime target remains unselected; implementation must remain framework-neutral until that choice is made. No production readiness is claimed.
