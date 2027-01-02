# NAPSE Foundation Reconstruction — roadmap

**Current phase:** ALDC P1 integrated; joint initiative currently advances through NAF P5  
**Initiative status:** P0 and P1 integrated. P2 identity/specification contracts and ALDC outbound adapter are implemented; the actual adapter-over-ASGI integration passed in ALDC workflow [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975). NAF FastAPI remains an in-process reference composition; staging deployment and production acceptance remain pending.

| Phase | Owner | Workstream | Status | Exit condition |
|---|---|---|---|---|
| P0 | ALDC + NAF | Context, task storage, legacy inventory and authority alignment | done | Source maps and both repositories resumable |
| P1 | ALDC | Minimum executable lifecycle core | done — merged PR #10 | Immutable domain records, valid transitions, scope/revision semantics, evidence, verification and authority/approval rules implemented; 39-test CI passed |
| P2 | NAF + ALDC | NAF AgentIdentity and AgentSpecification contracts/validation | contracts/adapter and in-process adapter integration verified | Versioned schema/identity, ALDC-authored values and outbound adapter are implemented; actual adapter-over-ASGI test passed; deployed service and staging remain pending |
| P3 | NAF | RuntimeBinding and safe execution | partial — contracts and reference dispatch integrated | RuntimeBinding/ExecutionRequest contracts and the later P5 authenticated in-process dispatcher, local idempotency and indeterminate outcomes exist; deployed runtime service and staging conformance remain |
| P4 | NAF | Session, state and context | done — NAF PR #4 | Session, RuntimeState and ContextSnapshot contracts, repository ports and optional SQLite continuity adapter integrated; production isolation/retention operations remain deployment concerns |
| P5 | NAF | Tools, connectors, provider adapters and policy enforcement | active — CHG-0005 through CHG-0009 reference slices merged | Production identity, external audit sink, distributed persistence, deployed HTTP service and real effect-boundary evidence accepted |
| P6 | NAF | Memory | backlog | Provenance, scopes, retention and retrieval justified by measured needs |
| P7 | NAF + ALDC | Evaluation execution and qualification handoff | backlog | NAF emits EvaluationRun facts; ALDC applies acceptance thresholds and qualification |
| P8 | NAF + ALDC | Thin SDK, REST, MCP and CLI surfaces | backlog | All surfaces project the same canonical services/contracts |
| P9 | Napse Digital Desktop | Human-facing integration | backlog | Desktop consumes ALDC/NAF contracts without duplicating authority |
| P10 | ALDC + NAF | Operational hardening | backlog | Deployment, secrets, backup/recovery, observability and rollback are verified |

## ALDC Core durability follow-up

- **CHG-0012:** approved local persistence slice for the existing ChangeAggregate and durable identifier allocation.
- **Decision:** [ADR-0010](../architecture/decisions/ADR-0010-durable-change-persistence.md).
- **Implementation status:** in progress on `feat/aldc-durable-change-registry-v2`; not merged or accepted as complete.
- **Scope:** standard-library SQLite adapter, typed JSON serialization, idempotent schema migration, optimistic revision checks and transactional ID reservation.
- **Non-goals:** API/service hosting, authentication, policy enforcement, external-effect authorization, distributed storage, production deployment and backup/restore.
- **Acceptance:** new persistence tests plus the full existing repository validator and unittest suite; record actual CI evidence before marking complete.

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

NAF owner selected FastAPI. PR #13 merged the Python/FastAPI in-process reference composition for ALDC-facing operations; its post-merge CI passed 216 tests and OpenAPI validation. The adapter in ALDC remains unchanged and its CHG-0002 acceptance is still the outbound-client slice only. Do not record a completed cross-repository integration until the actual `NafAgentFoundationAdapter` is exercised through HTTP against the NAF app.


## NAF FastAPI composition merge — 2026-12-18

NAF PR #13 merged as `dc65c4db8ad7d88d81a574dcee5327f21cd27bf1`; post-merge CI [50312094888](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50312094888) passed 216 tests and OpenAPI validation. ALDC CHG-0002 remains complete as the outbound adapter. The optional integration test at `tests/test_naf_fastapi_integration.py` is still unexecuted because the isolated ALDC workflow does not install/checkout the separate NAF repository. No network/staging connection is inferred.


## Combined ALDC–NAF integration runner (2026-12-18)

- ALDC PR #14 merged as `76999aa440e5d3677c686bf885aa069a8fd181d9`; PR #15 merged as `6fe9a0dbc0a621c5028fef13fd3f914b17d53272`.
- PR #15 adds a manual-only workflow that checks out private NAF into a sibling directory, installs the NAF test extra, and runs the actual ALDC `NafAgentFoundationAdapter` against the NAF FastAPI app over ASGI. Checkout credential persistence is disabled.
- The combined workflow [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975) passed. The secret-presence guard and private NAF checkout succeeded; the test `test_actual_aldc_adapter_drives_every_naf_operation_over_asgi_http` ran (not skipped): 1 test, `OK`.
- OPS-0002 is complete for the in-process integration runner. Its task record retains the least-privilege recommendation; the workflow logs do not expose or independently audit the PAT permission configuration.
- CHG-0010's in-process integration acceptance is complete. No deployed service or staging connectivity is inferred; P5/CHG-0009 production gates remain open.


## CHG-0003 — agent version transition control (cross-cutting; in progress)

ALDC PR #17 merged the initial project-scoped agent registration and Git-backed version reference. The follow-up lifecycle transition is being implemented in [ALDC PR #18](https://github.com/Napse-Digital/ALDC/pull/18), with the matching NAF execution-control contract in [NAF PR #16](https://github.com/Napse-Digital/napse-agent-framework/pull/16); both remain Draft pending review.

The accepted lifecycle sequence is: begin transition (block new execution admission) → NAF interrupt source-version executions and return complete quiescence/checkpoint receipt → ALDC human approval → activation → resume only outstanding checkpoints whose exact source version is active again. ALDC records interruption cause and checkpoint metadata but keeps only the current approved Git version pointer. Git remains the source of truth for prior specification versions. External effects completed before interruption are not compensated; unresolved effects must be reconciled by NAF before resume.

NAF PR #16 currently adds framework-neutral execution-control ports and exact-version checkpoint contracts, not a generic worker, API endpoints or durable checkpoint store. ALDC PR #18 adds the lifecycle state machine and receipt validation; its latest test/CI evidence is tracked in [CHG-0003](../../.napse/tasks/CHG-0003-agent-version-transition-control.md). Cross-repository adapter mapping and a concrete runtime adapter remain outstanding. Do not treat this domain/contract implementation as proof of real interruption/resume or production readiness.

## Engineering Agent implementation workstream

**Architecture:** accepted direction in [ADR-0009](../architecture/decisions/ADR-0009-engineering-agent-execution-boundary.md). **Runtime implementation:** pending; the repository's current Deep Agents/LangGraph references are architectural direction and adapter contracts, not proof of a running harness.

The first implementation must reuse the existing ALDC domain core, Change/ScopeRevision/WorkUnit/EngineeringExecution records, skills, prompts, workspace bootstrap and NAF/SCM adapters. It must support explicitly authorized multi-repository targets, including ALDC itself, without granting standing organization-wide access. It must remain possible to bootstrap and maintain ALDC with existing local Git/CI workflows before the agent is available.

The initial provider composition belongs to the ALDC harness adapter and may use LangChain integrations. It consumes NAF's provider-neutral capability/effect contract; NAF does not currently ship concrete provider API clients. Provider usage and data egress must be attributable and authorized.

Implementation sequence: (1) freeze the request/result and target-binding contract; (2) add adapter conformance tests for authorization, multi-target isolation and indeterminate outcomes; (3) compose Deep Agents with LangGraph and the existing skills; (4) add configured provider profiles and model adapters; (5) add durable pause/resume and evidence collection; (6) validate a task against ALDC itself and a separate authorized repository. No production/self-hosted claim is valid until these tests and deployment evidence exist.
