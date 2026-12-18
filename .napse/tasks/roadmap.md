# NAPSE Foundation Reconstruction — roadmap

**Current phase:** P1 in progress  
**Initiative status:** documentary baseline complete; minimum executable ALDC domain core under implementation.

| Phase | Owner | Workstream | Status | Exit condition |
|---|---|---|---|---|
| P0 | ALDC + NAF | Context, task storage, legacy inventory and authority alignment | done | Source maps and both repositories resumable |
| P1 | ALDC | Minimum executable lifecycle core | in_progress | Immutable domain records, valid transitions, scope/revision semantics, evidence, verification and authority/approval rules covered by tests |
| P2 | NAF + ALDC | NAF AgentIdentity and AgentSpecification contracts/validation | blocked by P1 acceptance | Versioned schema and identity contract implemented; ALDC remains value/registry authority |
| P3 | NAF | RuntimeBinding and safe execution | backlog | Runtime adapter, permission boundary, idempotency, timeout/cancel and indeterminate outcomes verified |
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
- Delivery completion requires evidence and an authorized human decision, but this phase does not perform deployment or implement the full policy/gate engine.
- Do not copy the legacy four-store stack or old Napse Core/Chavess responsibility into ALDC or NAF.
