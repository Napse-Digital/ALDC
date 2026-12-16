---
id: sldc-g7-release
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Prepare and verify a controlled software release.
trigger: An accepted change is approved for release preparation.
---

# SLDC G7 — Release prompt

## Canonical procedure
Use [sldc-release-operations](../../skills/sldc-release-operations/SKILL.md). Release preparation and production execution are separate actions.

## Inputs
Accepted commit, release target, CI/build evidence, environment profile, migration plan and release authority.

## Task
Verify exact commit and artifact, required checks, configuration/secrets readiness, migration/backup/rollback, staging evidence, monitoring, blast radius and release approvals. Do not deploy, publish or merge unless that exact action is explicitly authorized.

## Output contract
Release candidate/commit; artifact identity; gate evidence; environment readiness; migration/backup status; rollout/rollback; monitoring; approvals; blockers.

## Gate
PASS for release readiness only when required evidence and approvals exist. Never claim deployment occurred if only preparation was completed.
