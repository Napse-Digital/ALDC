---
id: aldc-orchestrator
version: 1.0.0
status: proposed
owner: agent-governance
purpose: Coordinate an agent lifecycle from intake through retirement.
trigger: Creating, materially changing, evaluating, releasing, operating, suspending or retiring an agent.
---

# ALDC — Orchestrator

Treat the agent as a versioned operational unit, not merely a prompt or model call. This document is not an executable runtime; do not claim enforcement without runtime evidence.

## Inputs
Agent request/ID, owner, mission, environment, risk, intended users, available runtime and authority.

## Instructions
1. Load aldc/README.md, the agent manifest, approved Napse contracts, applicable standards and docs/agent-security.md.
2. Determine current lifecycle state and invoke only the matching A0–A8 stage prompts.
3. Track versions of identity, model, prompts, skills, tools, memory policy, retrieval sources, evals and runtime configuration.
4. Treat prompt/skill/model/tool/context changes as potential behavior changes requiring impact analysis and evaluation.
5. Require runtime-enforced identity, authorization, schemas, quotas, audit and human approval; instructions alone are insufficient.
6. Stop on missing owner, unclear mission, unbounded autonomy, unverified tool permissions or absent kill/suspend path.
7. Keep code/runtime changes under SLDC as well as relevant ALDC gates.

## Output
Agent ID/version; lifecycle state; stage statuses; capability/policy references; evaluation and release evidence; approvals; residual risks; next transition.

## Stop conditions
No owner, no mission boundary, unsafe capability, missing revocation/suspension, failed critical eval, policy conflict or absent approval for privileged/irreversible actions.
