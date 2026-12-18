# ALDC session checkpoint

**Updated:** 2026-12-17 (America/Sao_Paulo)  
**Initiative:** NAPSE Foundation Reconstruction  
**Repository:** https://github.com/Napse-Digital/ALDC  
**Working branch:** codex/aldc-executable-core-p1  
**Current phase:** P1 — minimum executable ALDC domain core  
**Status:** implementation and internal verification complete; maintainer acceptance pending  
**Active Change:** CHG-0001

## Baseline

Phase 0 was merged into main. The issue tracker remains unconfigured. CHG-0001 is the bootstrap Change record for this first executable slice; it is stored as Markdown because the ALDC runtime cannot yet persist formal Change records.

## P1 result

A pure, dependency-free domain core now exists under aldc/core/. It models Project, Actor, Change, ScopeRevision, WorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification, RoleAssignment, AuthorityDecision and Approval. Pure commands implement scope revision, work decomposition, execution/retry, evidence, verification, authority decisions and evidence-backed completion.

The core remains in-memory. It is not an ALDC service, database, API, policy engine, remote orchestrator or production authorization boundary.

## Test-first evidence

- Tests-only commit before the first implementation: 231b3359ad78d0b98af5179f2e68814563e3943b.
- Initial RED (expected missing-module failure): https://github.com/Napse-Digital/ALDC/actions/runs/50196434582.
- Additional scope/authority tests were committed separately before their corrections; RED runs: https://github.com/Napse-Digital/ALDC/actions/runs/50197148496 and https://github.com/Napse-Digital/ALDC/actions/runs/50197436644.
- GREEN after the domain corrections: https://github.com/Napse-Digital/ALDC/actions/runs/50197515771.
- Final test-only assertions: commit e36d70baee60846429ea0eef3c6c5e3c694d13cc.
- Final GREEN: https://github.com/Napse-Digital/ALDC/actions/runs/50197622336 — repository validator PASS, 39 tests PASS.

## Review

- Specification review: pass for CHG-0001's bounded scope.
- Engineering standards review: pass; stdlib-only, pure commands and immutable records, no infrastructure/runtime additions.
- Security review: bounded pass with residual risks clearly recorded; no authentication, trusted role provisioning, durable/tamper-resistant audit store, concurrency control or policy enforcement is implemented.

## Current handoff

- Work item: [P1 core](tasks/p1-executable-core.md)
- Architecture decision: [ADR-0006](../../docs/architecture/decisions/ADR-0006-initial-executable-domain-core.md)
- Change record: [CHG-0001](changes/CHG-0001-aldc-executable-core-p1.md)
- PR: https://github.com/Napse-Digital/ALDC/pull/10 (draft; not merged).
- Human maintainer acceptance of the exact diff remains pending.


## CHG-0002 — NAF agent-foundation adapter

- PR: https://github.com/Napse-Digital/ALDC/pull/11 (merged)
- Merge commit: a4a31623d8367a607f1df9454bfa39ad80044b8c
- Tests-first RED: [50215160658](https://github.com/Napse-Digital/ALDC/actions/runs/50215160658) failed on the absent adapter module; existing 40 tests passed.
- PR CI: [50216794298](https://github.com/Napse-Digital/ALDC/actions/runs/50216794298) passed 52 tests.
- Post-merge main CI: [50217069713](https://github.com/Napse-Digital/ALDC/actions/runs/50217069713) passed 52 tests and repository validation.
- Provides NAF AgentIdentity create/read, specification validation, RuntimeBinding registration and EvaluationRun request through an injected outbound transport and audience-specific token provider.
- No token cache; HTTPS-only; response validation; correlation/idempotency headers; no automatic retry of ambiguous mutating POSTs.
- ADR-0007 and the interface/architecture contracts record the authority boundary.
- NAF has no deployed HTTP composition root yet. The outbound adapter is implemented against its OpenAPI projection; live staging connectivity remains unverified. Feature branch was automatically removed after merge.
- P1 human maintainer acceptance remains pending; CHG-0002 does not itself unblock P2 lifecycle implementation.
