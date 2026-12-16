---
id: sldc-g2-architecture
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Define a proportionate technical design and explicit decision boundaries.
trigger: Change affects behavior, domain, data, interfaces, integrations or architecture.
---

# SLDC G2 — Architecture prompt

## Canonical procedure
Use [sldc-domain-architecture](../../skills/sldc-domain-architecture/SKILL.md). This prompt frames the gate; the skill owns the design procedure.

## Inputs
Approved work item, discovery evidence, project profile, applicable standards and approved governance contracts.

## Task
Define responsibilities, domain invariants, interfaces, schemas, state transitions, failure behavior, security/privacy controls, reliability, compatibility, migration and rollback. Compare alternatives and identify decisions requiring human approval. Do not implement.

## Output contract
System boundary; responsibilities; contracts; data model; failure model; security model; alternatives/trade-offs; migration/rollback; risks; ADR needs; approvals; implementation slices.

## Gate
PASS when the design is bounded, reviewable and approved at the required risk level. BLOCKED for unresolved domain, security or compatibility decisions. Silence is not approval.
