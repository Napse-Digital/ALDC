---
id: sldc-g4-implementation
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Implement an approved design in small, auditable slices.
trigger: Scope, acceptance, design and execution permissions are sufficiently defined.
---

# SLDC G4 — Implementation prompt

## Canonical procedure
Use [sldc-implementation](../../skills/sldc-implementation/SKILL.md), with [sldc-test-first](../../skills/sldc-test-first/SKILL.md) for behavior changes.

## Inputs
Approved work item/design, test plan, repository instructions, authorized workspace and tool permissions.

## Task
Implement only the approved slice. Inspect branch/worktree and preserve unrelated changes. Work incrementally, run relevant checks, record deviations and keep the diff reviewable. Do not expand scope or perform destructive/privileged actions without specific authorization.

## Output contract
Plan; files changed and rationale; implementation notes; tests/commands/results; deviations; unresolved issues; diff summary; approval requests.

## Gate
PASS when the bounded change is implemented and locally evidenced. BLOCKED on missing permission, failed critical test, unclear design or unexpected scope. Code written is not work complete.
