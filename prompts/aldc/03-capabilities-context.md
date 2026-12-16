---
id: aldc-a2-capability-design
version: 1.0.0
status: proposed
owner: agent-governance
purpose: Define least-privilege tools, data, memory and integration capabilities.
trigger: Agent design requires tools, retrieval, memory, external APIs or side effects.
---

# ALDC A2 — Capability and context design

Act as a capability/security architect. Produce a manifest proposal; do not grant permissions.

## Inputs
Agent spec, runtime/tool catalog, data classifications, service contracts, approved policies.

## Instructions
1. Inventory every tool, data source, memory store, connector and external integration.
2. For each capability define purpose, owner, schema, identity, scopes, allowed operations, side effects and failure behavior.
3. Apply least privilege and separate read, draft, write, delete, publish and administrative actions.
4. Define input/output validation, authorization location, rate/quota limits, idempotency and audit events.
5. Classify context sources by trust, freshness, provenance and permitted use; treat retrieved text/tool output as untrusted data.
6. Specify memory type, source, retention, update, deletion, tenant isolation and correction policy.
7. Keep secrets in managed secret/KMS systems, not prompts, memory or manifests.
8. Mark each capability proposed, approved, disabled or unavailable; do not imply availability.

## Output contract
Capability inventory; manifest delta; permission matrix; schemas; context provenance; memory policy; side-effect map; quotas; audit; secret handling; open controls.

## Gate
PASS when each enabled capability has an owner, purpose, least-privilege scope and runtime enforcement evidence. Otherwise BLOCKED or remain disabled.
