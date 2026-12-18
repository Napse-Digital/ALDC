# NAPSE Foundation Reconstruction — roadmap

**Current phase:** P0 complete  
**Initiative status:** documentary baseline complete; executable ALDC core not started.

| Phase | Owner | Workstream | Status | Exit condition |
|---|---|---|---|---|
| P0 | ALDC + NAF | Context, task storage, legacy inventory and authority alignment | done | Both repositories resumable; legacy map persisted; registry/runtime-binding terms aligned |
| P1 | ALDC | Minimum executable lifecycle core | backlog | Core domain operations, transitions, authority/policy checks and evidence semantics are executable and tested without NAF |
| P2 | NAF + ALDC | NAF AgentIdentity and AgentSpecification contracts/validation | backlog | Versioned schema and identity contract implemented; ALDC remains value/registry authority |
| P3 | NAF | RuntimeBinding and safe execution | backlog | Runtime adapter, permission boundary, idempotency, timeout/cancel and indeterminate outcomes verified |
| P4 | NAF | Session, state and context | backlog | Distinct semantics, isolation and retention contracts implemented |
| P5 | NAF | Tools, connectors, provider adapters and policy enforcement | backlog | Capabilities declared; effectful operations authorized at execution boundary |
| P6 | NAF | Memory | backlog | Provenance, scopes, retention and retrieval justified by measured needs |
| P7 | NAF + ALDC | Evaluation execution and qualification handoff | backlog | NAF emits EvaluationRun facts; ALDC applies acceptance thresholds and qualification |
| P8 | NAF + ALDC | Thin SDK, REST, MCP and CLI surfaces | backlog | All surfaces project the same canonical services/contracts |
| P9 | Napse Digital Desktop | Human-facing integration | backlog | Desktop consumes ALDC/NAF contracts without duplicating authority |
| P10 | ALDC + NAF | Operational hardening | backlog | Deployment, secrets, backup/recovery, observability and rollback are verified |

## P1 initial scope — ALDC core

Planned domain objects:
- Project
- Change
- ScopeRevision
- WorkUnit
- EngineeringExecution
- ArtifactReference
- Evidence
- Verification
- Approval / AuthorityDecision

Planned capabilities:
- valid lifecycle transitions and invariants;
- scoped authority and policy decisions;
- evidence provenance and verification records;
- approval records tied to exact scope/snapshot;
- blocked, waived and non-applicable gate semantics;
- failure attempts, recovery relationships and bounded automatic retry rules;
- independent tests and a Deep Agents adapter over authorized operations.

## Sequencing guardrails

- ALDC core must not require a running NAF.
- Deep Agents is the harness, not domain authority; the core enforces what it is allowed to do.
- Do not make Chavess a dependency.
- Do not select persistence or deployment infrastructure before domain requirements and constraints justify it.
- NAF must not absorb ALDC Change, mission, task or approval governance.
- Future implementation work is decomposed into bounded tasks after the relevant phase specification and architecture are reviewed.
