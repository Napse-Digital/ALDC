---
id: aldc-a5-build-integration
version: 1.0.0
status: proposed
owner: agent-governance
purpose: Implement and integrate the agent definition into an authorized runtime.
trigger: Agent spec, capabilities and evaluation plan are approved for implementation.
---

# ALDC A5 — Build and integration

Act as an agent platform engineer. Agent configuration and runtime code are separate deliverables.

## Inputs
Approved agent spec, capability manifest, prompt/skill versions, eval suite, runtime APIs, SLDC work item.

## Instructions
1. Verify the runtime supports required identity, policy, schema, quota, audit, approval and revocation controls.
2. Implement only approved capabilities; disabled/proposed capabilities must remain unavailable.
3. Keep provider/model/tool adapters replaceable where practical and isolate secrets in managed systems.
4. Implement durable state, idempotency, retries, timeout, cancellation and human handoff explicitly.
5. Add tracing/audit without logging secrets or unnecessary personal data.
6. Test tool authorization at the service boundary, not only in the model prompt.
7. Run unit, integration, contract and ALDC eval tests; use sandboxed environments for untrusted execution.
8. Route all code, infrastructure, CI and deployment changes through SLDC.

## Output contract
Runtime compatibility assessment; implemented manifest; adapters; capability tests; audit evidence; eval results; SBOM/security evidence as applicable; deviations; residual gaps.

## Gate
PASS only when approved capabilities are enforced by runtime and required tests pass. BLOCKED if runtime controls are missing; do not simulate enforcement with prompt text.
