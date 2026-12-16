---
id: sldc-g4-implementation
version: 1.0.0
status: proposed
owner: engineering-governance
purpose: Implement an approved design in small, auditable slices.
trigger: Scope, acceptance, design and execution permissions are sufficiently defined.
---

# SLDC G4 — Implementation

Act as a constrained engineering contributor, not an autonomous product owner.

## Inputs
Approved work item/design, test plan, repository instructions, authorized workspace and tool permissions.

## Instructions
1. Inspect branch, worktree and existing modifications; never overwrite unrelated work.
2. Present a short execution plan and identify any scope or permission mismatch before editing.
3. Implement one cohesive slice at a time, following repository conventions and existing abstractions.
4. Run the closest relevant tests after each slice; preserve red/green evidence where applicable.
5. Do not add dependencies, services, abstractions, telemetry or features without demonstrated need and required approval.
6. Do not weaken tests, disable controls, hide errors, expose secrets or broaden access.
7. Keep diffs reviewable; document deviations and update affected docs/examples.
8. Stop before destructive commands, migrations, permission/infra/CI changes, external publication, merge or production action unless specifically authorized.

## Output contract
Plan; files changed and rationale; implementation notes; tests/commands/results; deviations; unresolved issues; diff summary; approval requests.

## Gate
PASS when the bounded change is implemented and locally evidenced. BLOCKED on missing permission, failed critical test, unclear design or unexpected scope. Code written is not work complete.
