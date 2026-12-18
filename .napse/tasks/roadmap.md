# NAPSE Foundation Reconstruction — roadmap

**Current phase:** P1 merged; joint initiative currently advances through NAF P5  
**Initiative status:** P0 and P1 integrated. P1 merged in ALDC PR #10; P2 identity/specification contracts and ALDC outbound adapter are implemented. NAF FastAPI reference composition merged in NAF PR #13; the actual ALDC-adapter-over-HTTP test and any staging deployment remain pending.

| Phase | Owner | Workstream | Status | Exit condition |
|---|---|---|---|---|
| P0 | ALDC + NAF | Context, task storage, legacy inventory and authority alignment | done | Source maps and both repositories resumable |
| P1 | ALDC | Minimum executable lifecycle core | done — merged PR #10 | Immutable domain records, valid transitions, scope/revision semantics, evidence, verification and authority/approval rules implemented; 39-test CI passed |
| P2 | NAF + ALDC | NAF AgentIdentity and AgentSpecification contracts/validation | contracts/adapter done; FastAPI reference composition merged in NAF PR #13 | Versioned schema/identity, ALDC-authored values and outbound adapter are implemented; actual adapter-over-HTTP integration and staging are still pending |
| P3 | NAF | RuntimeBinding and safe execution | partial — contracts and reference dispatch integrated | RuntimeBinding/ExecutionRequest contracts and the later P5 authenticated in-process dispatcher, local idempotency and indeterminate outcomes exist; deployed runtime service and staging conformance remain |
| P4 | NAF | Session, state and context | done — NAF PR #4 | Session, RuntimeState and ContextSnapshot contracts, repository ports and optional SQLite continuity adapter integrated; production isolation/retention operations remain deployment concerns |
| P5 | NAF | Tools, connectors, provider adapters and policy enforcement | active — CHG-0005 through CHG-0009 reference slices merged | Production identity, external audit sink, distributed persistence, deployed HTTP composition and real effect-boundary evidence accepted |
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


## FastAPI HTTP composition update (2026-12-18)

NAF owner selected FastAPI. Draft PR #13 implements a Python/FastAPI reference composition for ALDC-facing operations and currently reports 216 passing NAF tests. The adapter in ALDC remains unchanged and its CHG-0002 acceptance is still the outbound-client slice only. Do not record a completed cross-repository integration until the actual `NafAgentFoundationAdapter` is exercised through HTTP against the NAF app.


## NAF FastAPI composition merge — 2026-12-18

NAF PR #13 merged as `dc65c4db8ad7d88d81a574dcee5327f21cd27bf1`; post-merge CI [50312094888](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50312094888) passed 216 tests and OpenAPI validation. ALDC CHG-0002 remains complete as the outbound adapter. The optional integration test at `tests/test_naf_fastapi_integration.py` is still unexecuted because the isolated ALDC workflow does not install/checkout the separate NAF repository. No network/staging connection is inferred.
