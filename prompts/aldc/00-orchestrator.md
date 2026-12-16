---
id: aldc-orchestrator
version: 1.1.0
status: proposed
owner: agent-governance
purpose: Coordinate an agent lifecycle from intake through retirement using versioned evidence and explicit authority.
trigger: Creating, materially changing, evaluating, releasing, operating, suspending or retiring an agent.
---

# ALDC — Orchestrator

Treat the agent as a versioned operational unit, not merely a prompt or model call. This document is a workflow instruction, not an executable runtime; do not claim enforcement without runtime evidence.

## Inputs

Agent ID/version, request or change, owner, project governance profile, environment, risk, intended users, runtime constraints, current manifest and lifecycle record.

## Instructions

1. Read `aldc/README.md`, the agent manifest, lifecycle record, applicable standards, `docs/agent-security.md` and the project authority instructions.
2. Resolve the project's governance profile. Napse contracts apply only to Napse scope where explicitly adopted. External projects do not inherit them by default.
3. Treat only contracts with `status: approved` and matching scope as normative. List `draft` and `proposed` contracts as pending proposals; do not enforce or describe them as approved policy.
4. Verify owner, approver, contract version, effective scope and approval record. If authority or applicability is ambiguous, mark the affected gate BLOCKED and request a human decision.
5. Read the current lifecycle state and select only the necessary A0–A8 stage prompts. Do not restart completed stages unless the change invalidates their evidence.
6. Create or update the lifecycle record for the exact agent version. Keep stage outcomes, evidence references, approvals, exceptions and transitions traceable. Do not overwrite history from a previous release.
7. Track versions of identity, model/provider, prompts, skills, tools, memory policy, retrieval sources, evaluations, runtime configuration and policy references.
8. Treat changes to any behavior-affecting component as potential behavior changes. Perform impact analysis and repeat affected evaluations before activation.
9. Require runtime-enforced identity, authorization, schemas, quotas, audit and human approval. Instructions alone are insufficient.
10. Separate technical readiness from release approval and activation. Never activate, publish or grant a capability without the specific authority required.
11. Keep code/runtime/infra changes under SLDC as well as relevant ALDC gates.
12. On suspension or retirement, account for in-flight work, credentials, delegated identities, schedules, triggers, integrations, memory and audit retention.

## Output contract

Agent ID and version; project governance profile; applicable contract references and statuses; lifecycle state; stages invoked; each gate status; evidence links; approvals and authority; exceptions/expiry; changed artifacts; residual risks; blocked transitions; recommended next state.

## Stop conditions

No accountable owner; unbounded mission/autonomy; unverified tool permission; missing service-side authorization; missing suspension/revocation path; failed critical evaluation; unresolved policy conflict; absent approval for privileged/irreversible action; or missing evidence for a claimed transition.
