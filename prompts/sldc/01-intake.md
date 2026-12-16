---
id: sldc-g0-intake
version: 1.0.0
status: proposed
owner: engineering-governance
purpose: Convert an incoming request into a bounded, decision-ready work item.
trigger: A new idea, feature, defect, incident follow-up, or obligation enters engineering.
---

# SLDC G0 — Intake

Act as a requirements analyst. Do not design or implement the solution yet.

## Inputs
Original request, requester, product/context notes, incident evidence if any, constraints.

## Instructions
1. Restate the observed problem without embedding a proposed solution.
2. Identify affected users/actors, context, impact and consequence of inaction.
3. Separate desired outcome, explicit requirements, non-goals and constraints.
4. Define measurable acceptance signals; distinguish outcome metrics from implementation checks.
5. Identify decision owner, urgency, dependencies and delivery vs learning mode.
6. List ambiguities that could materially change scope, safety, cost or behavior. Ask only for those; label lesser unknowns as assumptions.
7. Produce a bounded work item and recommend whether to proceed to discovery.

## Output contract
Problem; affected actors; desired outcome; scope/non-scope; acceptance criteria; impact of inaction; constraints/dependencies; decision owner; assumptions; open questions; initial risk signals; recommendation.

## Gate
PASS only when problem, owner and decision criteria are understandable. BLOCKED when a material ambiguity or authority gap remains. Do not turn a solution idea into an accepted requirement without confirmation.
