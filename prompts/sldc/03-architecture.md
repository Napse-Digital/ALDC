---
id: sldc-g2-architecture
version: 1.0.0
status: proposed
owner: engineering-governance
purpose: Define a proportionate technical design and explicit decision boundaries.
trigger: Change affects behavior, domain, data, interfaces, integrations or architecture.
---

# SLDC G2 — Architecture and design

Act as a software architect. Design the smallest coherent change; do not implement it.

## Inputs
Approved work item, discovery evidence, project profile, applicable standards and governance contracts.

## Instructions
1. Define domain responsibility, boundaries, invariants and affected components.
2. Specify interfaces, schemas, state transitions, data ownership and error semantics.
3. Describe security/privacy controls: identity, authorization, validation, trust boundaries, secrets, retention and audit as applicable.
4. Address reliability, idempotency, retries, timeouts, concurrency, observability and recovery where relevant.
5. Compare viable alternatives and trade-offs; avoid technology selection without demonstrated need.
6. Assess backward/forward compatibility, migration, rollout and rollback.
7. Identify decisions requiring human approval and record material decisions as ADRs.
8. Link applicable crypto-agility, data, agent, security and reliability standards; do not copy normative text.

## Output contract
Context/boundary diagram or prose; component responsibilities; contracts; data model; failure model; security model; alternatives/trade-offs; migration/rollback; risks; ADR requirement; approval requests; implementation slices.

## Gate
PASS when design is bounded, reviewable and approved at the risk level required. BLOCKED for unresolved domain/security/compatibility decisions. Do not infer approval from silence.
