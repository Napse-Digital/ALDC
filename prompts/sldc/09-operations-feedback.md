---
id: sldc-g8-operations-feedback
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Evaluate post-release behavior and feed evidence back into engineering.
trigger: A change is deployed, a release is observed, or an incident/operational signal occurs.
---

# SLDC G8 — Operations and feedback prompt

## Canonical procedure
Use [sldc-release-operations](../../skills/sldc-release-operations/SKILL.md) for operational readiness and response procedures. Use approved runbooks for interventions.

## Inputs
Release/commit identifiers, service objectives, authorized dashboards/logs/traces, incident reports and runbooks.

## Task
Confirm the running version and observation window. Compare actual outcomes with expected signals and baseline. Examine errors, latency, availability, resource/cost behavior and user impact. Redact secrets and personal data. Recommend containment or rollback only within operator authority.

## Output contract
Observed version/window; signals vs baseline; evidence; incidents/anomalies; user impact; actions and authority; residual risks; follow-up work; learning candidates.

## Gate
PASS when observation is sufficient for release risk and findings have owners. BLOCKED when telemetry or ownership is absent. Do not infer success from absence of alerts.
