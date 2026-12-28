> Archived from `.napse/tasks/` on 2026-12-28. Historical execution/acceptance record; not a canonical ALDC Change or WorkUnit. The normative Change definition and current roadmap remain under `docs/engineering/`.

# P1 — Minimum executable ALDC domain core

**Task ID:** ALDC-P1-CORE  
**Change:** [CHG-0001](../../docs/engineering/changes/CHG-0001-aldc-executable-core-p1.md)  
**Status:** done — merged in ALDC PR #10  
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

Included rules: Change lifecycle transition validity, append-only scope revisions, exploratory-to-delivery promotion, acyclic WorkUnit dependencies, execution-attempt history, exact scope binding for evidence/verification/approval, human-only authority, reviewer separation and evidence-backed completion.

Excluded: persistence, policy-bundle engine, waivers, full gate engine, remote adapters, API/MCP/CLI, harness orchestration and deployment. Their contracts remain future work.

## Test-first execution and evidence

1. Behavioral tests were committed before production code: `231b3359ad78d0b98af5179f2e68814563e3943b`.
2. Initial RED: [run 64](https://github.com/Napse-Digital/ALDC/actions/runs/50196434582), missing `aldc.core` import as expected.
3. Implementation: `531e26e94c350f3845f6655616ae9b872e9323f7`; initial GREEN [run 67](https://github.com/Napse-Digital/ALDC/actions/runs/50196836685).
4. Three review gaps were captured as tests first; RED [run 71](https://github.com/Napse-Digital/ALDC/actions/runs/50197148496), then fixed and GREEN [run 73](https://github.com/Napse-Digital/ALDC/actions/runs/50197251779).
5. Two scope lifecycle gaps were captured as tests first; RED [run 76](https://github.com/Napse-Digital/ALDC/actions/runs/50197436644), then fixed and GREEN [run 78](https://github.com/Napse-Digital/ALDC/actions/runs/50197515771).
6. Final constructor, timestamp and execution-state assertions were added in test-only commit `e36d70baee60846429ea0eef3c6c5e3c694d13cc`.
7. Final CI: [run 80](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) — repository validator PASS; all 39 tests PASS.

## Review result

- **Specification:** pass for the approved P1 boundary.
- **Engineering standards:** pass; standard library only, pure immutable records/commands, no infrastructure or runtime framework additions.
- **Security:** bounded pass. Actor and RoleAssignment checks are not authentication or external authorization. No durable/tamper-resistant persistence or policy engine exists yet.

## Decisions already made for this slice

- Python standard library only, matching the existing repository test/tooling environment.
- Package remains under `aldc/core/`; do not migrate to reserved `src/`.
- Pure domain core with explicit immutable inputs/outputs; no database decision yet.
- Approval validation is domain-level only; authentication and trusted authority provisioning remain external.
- Test-first is mandatory for all new behavior and fixes.

## Risks and limitations

- An in-memory aggregate is not durable persistence; event append-only semantics are local to an aggregate value.
- A passed RoleAssignment is not proof of authenticated identity or authority provisioning.
- No concurrency control or tamper-resistant audit store exists yet.
- A stored Verification is evidence for its exact ScopeRevision, not automatic qualification under every project policy.
- This phase does not execute deployment or certify delivery; policy/gate, waiver, persistence and integration slices must be separately specified and tested.

## Handoff

PR #10 merged 2026-12-18: https://github.com/Napse-Digital/ALDC/pull/10. Merge commit: `1cc593b338ba849f789bf2b98feb99d59ca9471b`. Final CI [50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) passed the repository validator and all 39 tests.

This closes P1 implementation. It does not add persistence, API/service hosting, trusted authentication, external authorization or production deployment.
