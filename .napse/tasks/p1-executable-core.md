# P1 — Minimum executable ALDC domain core

**Task ID:** ALDC-P1-CORE  
**Change:** [CHG-0001](../changes/CHG-0001-aldc-executable-core-p1.md)  
**Status:** in_progress  
**Priority:** P1  
**Owner repository:** Napse-Digital/ALDC  
**Parent initiative:** NAPSE Foundation Reconstruction  
**Risk:** R2 — authority and lifecycle semantics  
**Implementation path:** `aldc/core/` (preserve the existing repository layout)

## Problem

The ALDC repository has a detailed conceptual lifecycle model and reusable engineering skills, but no executable domain model or state-transition enforcement. Its own development and future NAF reconstruction therefore cannot yet rely on ALDC's domain invariants in code.

## Outcome

A small, pure Python domain core exposes immutable records and commands for Change-centered engineering work. Its behavior is independently testable, deterministic and free of runtime-framework dependencies.

## Explicit scope

Included objects: Project, Actor, RoleAssignment, Change, ScopeRevision, ChangeWorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification, AuthorityDecision and Approval.

Included rules: Change lifecycle transition validity, append-only scope revisions, exploratory-to-delivery promotion, acyclic WorkUnit dependencies, execution-attempt history, exact scope binding for evidence/verification/approval, human-only approval, reviewer separation and evidence-backed completion.

Excluded: persistence, policy-bundle engine, waivers, full gate engine, remote adapters, API/MCP/CLI, harness orchestration and deployment. Their contracts remain future work.

## Test plan — before code

Use the existing `unittest` runner (Python 3.12 in CI), with no new dependency.

- Constructors reject empty identifiers, naive timestamps and invalid state combinations.
- Creation produces Change + ScopeRevision 1.
- Scope revision appends history; verification on the old scope is no longer current.
- Promotion creates a new delivery Change and preserves exploratory origin.
- WorkUnit graph rejects missing dependencies and cycles.
- Execution requires ready dependencies; failures are not overwritten by retries.
- Artifact/Evidence references must belong to the same Change and ScopeRevision.
- Satisfied verification requires evidence and exact current scope.
- Agent approval, unauthorized role, expired role, reviewer self-approval and stale-scope approval are rejected.
- Delivery completion is blocked without current verification and accepted human decision.
- Exploratory Change can complete without a delivery artifact.
- Invalid lifecycle transitions are rejected.

## Implementation sequence

1. Add the failing behavioral tests only; run CI to observe RED.
2. Implement immutable domain records and validation.
3. Implement pure commands and append-only aggregate updates.
4. Run targeted tests and full repository unittest CI.
5. Perform independent standards/spec and proportional security reviews.
6. Update CHG-0001, the project checkpoint and roadmap with exact evidence.

## Decisions already made for this slice

- Python standard library only, matching the existing repository test/tooling environment.
- Package remains under `aldc/core/`; do not migrate to reserved `src/`.
- Pure domain core with explicit immutable inputs/outputs; no database decision yet.
- Approval validation is domain-level only; authentication and trusted authority provisioning remain external.
- Test-first is mandatory for all new behavior and fixes.

## Risks and limitations

- An in-memory aggregate is not durable persistence.
- A passed RoleAssignment is not proof of authenticated identity.
- A stored verification is not automatically sufficient for every project policy.
- This phase does not execute deployment or certify delivery; future policy/gate and integration slices must decide which evidence is required for each target.
