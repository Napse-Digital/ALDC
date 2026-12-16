---
id: sldc-g0-intake
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Convert an incoming request into a bounded, decision-ready work item.
trigger: A new idea, feature, defect or obligation enters engineering.
---

# SLDC G0 — Intake prompt

## Canonical procedure
Use [sldc-intake](../../skills/sldc-intake/SKILL.md) for the intake procedure. Do not reproduce or override that skill here.

## Inputs
Original request, requester, product context and constraints.

## Task
Produce a problem statement without embedding an unapproved solution. Identify affected actors, desired outcome, scope/non-scope, acceptance signals, decision owner, dependencies, assumptions and material unknowns.

## Output contract
Problem; actors; outcome; scope; acceptance criteria; impact of inaction; constraints; owner; assumptions; open questions; initial risk; recommendation.

## Gate
PASS only when problem, owner and decision criteria are understandable. BLOCKED when material ambiguity or authority gap remains. Do not turn a solution idea into an accepted requirement without confirmation.
