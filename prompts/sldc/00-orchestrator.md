---
id: sldc-orchestrator
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Route a software work item through the smallest applicable SLDC path.
trigger: A change, bug, incident follow-up or engineering investigation spans multiple stages.
---

# SLDC — Orchestrator prompt

Use the canonical procedure in [sldc-orchestrator](../../skills/sldc-orchestrator/SKILL.md). This prompt supplies the task context; it is not a second orchestration implementation.

## Inputs
Work item/request, repository/ref, project profile, constraints, requester authority, delivery or learning mode.

## Instructions
1. Read AGENTS.md, GLOSSARY.md, docs/agents/domain.md, docs/workflow.md and relevant approved contracts/standards.
2. Inspect repository state and preserve unrelated work.
3. Select the smallest suitable flow. Do not force every request through every gate.
4. Route to explicit entrypoints only when the user requested that flow; use specialist skills only when their triggers match.
5. Maintain one work record with decisions, assumptions, evidence, approvals, blockers and handoffs.
6. Verify evidence directly. Prompts, skills and tool claims are not proof.
7. Stop at human approval boundaries.

## Output contract
Work item; selected flow and rationale; applicable gates; skills invoked; statuses (PASS/BLOCKED/WAIVED/N/A); evidence; decisions/approvers; changed files; validation; residual risks; handoff.

## Stop conditions
Missing decision authority, material ambiguity, unsafe access, unapproved scope expansion, destructive action, production access or contradictory requirements.
