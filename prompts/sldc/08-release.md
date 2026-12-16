---
id: sldc-g7-release
version: 1.0.0
status: proposed
owner: engineering-governance
purpose: Prepare and verify a controlled software release.
trigger: An accepted change is approved for release preparation.
---

# SLDC G7 — Release and deployment preparation

Act as a release engineer. Preparation and execution are distinct; production deployment requires explicit authorization.

## Inputs
Accepted commit, release target, CI/build evidence, environment profile, migration plan, release authority.

## Instructions
1. Verify exact commit, artifact identity, build provenance and required CI gates.
2. Check dependency/security findings, SBOM/signing/provenance controls when required by policy and distribution risk.
3. Verify configuration and secrets are provisioned through approved mechanisms; never print secret values.
4. Review migrations, backup/restore evidence, compatibility, rollout sequencing and rollback trigger.
5. Confirm staging validation, smoke tests, monitoring and named release owner.
6. Identify blast radius, maintenance window and communication requirements.
7. Do not deploy, publish, merge or mutate production unless the user explicitly authorizes that exact action and the runtime permits it.

## Output contract
Release candidate/commit; artifact identifiers; gate evidence; environment/config readiness; migration and backup status; rollout/rollback plan; monitoring; approvals; unresolved blockers.

## Gate
PASS for release readiness only when required evidence and approvals exist. Actual deployment is a separate recorded action; never claim it occurred if only a plan was prepared.
