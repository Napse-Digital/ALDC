# NAPSE Foundation Reconstruction — roadmap

**Current phase:** P1 merged; joint initiative currently advances through NAF P5  
**Initiative status:** P0 and P1 integrated. P1 merged in ALDC PR #10; P2 identity/specification contracts and ALDC outbound adapter are implemented. Live staging connectivity remains blocked by the absence of a deployed NAF HTTP composition root.

| Phase | Owner | Workstream | Status | Exit condition |
|---|---|---|---|---|
| P0 | ALDC + NAF | Context, task storage, legacy inventory and authority alignment | done | Source maps and both repositories resumable |
| P1 | ALDC | Minimum executable lifecycle core | in_progress — acceptance pending | Immutable domain records, valid transitions, scope/revision semantics, evidence, verification and authority/approval rules covered by tests and maintainer-approved |
| P2 | NAF + ALDC | NAF AgentIdentity and AgentSpecification contracts/validation | done — NAF PR #2 and ALDC adapter PR #11 | Versioned schema/identity, ALDC-authored values and outbound identity/specification adapter are implemented; live HTTP staging connectivity is a separate pending integration gate |
| P3 | NAF | RuntimeBinding and safe execution | partial foundation in NAF; integrated deployment pending | Contracts, central reference dispatcher, local idempotency and indeterminate outcomes exist; real runtime service, credential-bearing adapters and staging conformance remain |
| P4 | NAF | Session, state and context | backlog | Distinct semantics, isolation and retention contracts implemented |
| P5 | NAF | Tools, connectors, provider adapters and policy enforcement | backlog | Capabilities declared; effectful operations authorized at execution boundary |
| P6 | NAF | Memory | backlog | Provenance, scopes, retention and retrieval justified by measured needs |
| P7 | NAF + ALDC | Evaluation execution and qualification handoff | backlog | NAF emits EvaluationRun facts; ALDC applies acceptance thresholds and qualification |
| P8 | NAF + ALDC | Thin SDK, REST, MCP and CLI surfaces | backlog | All surfaces project the same canonical services/contracts |
| P9 | Napse Digital Desktop | Human-facing integration | backlog | Desktop consumes ALDC/NAF contracts without duplicating authority |
| P10 | ALDC + NAF | Operational hardening | backlog | Deployment, secrets, backup/recovery, observability and rollback are verified |

## P1 sequencing guardrails

- Tests are written and run before production code.
- Work is tracked under CHG-0001; a material scope expansion requires a new ScopeRevision.
- The package remains under aldc/core/; no src/ migration is included.
- No database, FastAPI, CLI, MCP, Deep Agents or LangGraph dependency is introduced.
- Domain-level role assignment is not authentication or an external permission boundary.
- Scope changes cannot proceed while an execution is running; they invalidate old verification currency and reopen previously executed/completed WorkUnits while preserving history.
- Delivery completion requires evidence and an authorized human decision, but this phase does not perform deployment or implement the full policy/gate engine.
- Do not copy the legacy four-store stack or old Napse Core/Chavess responsibility into ALDC or NAF.


## Reconciled evidence (2026-12-18)

- P1 CHG-0001 merged in [PR #10](https://github.com/Napse-Digital/ALDC/pull/10), merge commit `1cc593b338ba849f789bf2b98feb99d59ca9471b`; final CI [50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) passed the repository validator and 39 tests.
- P2 identity/specification contracts are integrated in NAF PR #2; ALDC outbound integration adapter is integrated in [PR #11](https://github.com/Napse-Digital/ALDC/pull/11), with 52-test PR and post-merge CI.
- PR #11 is a client against the NAF OpenAPI projection. It is not a live network connection: deployed NAF HTTP handlers/composition and staging configuration remain absent.
- The joint NAF roadmap is currently in P5 (runtime effects, authorization and adapters). ALDC's P1 state must not be used as a proxy for production readiness of the wider initiative.
