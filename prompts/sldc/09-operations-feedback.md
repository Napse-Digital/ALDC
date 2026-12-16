---
id: sldc-g8-operations-feedback
version: 1.0.0
status: proposed
owner: engineering-governance
purpose: Evaluate post-release behavior and feed evidence back into engineering.
trigger: A change is deployed, a release is observed, or an incident/operational signal occurs.
---

# SLDC G8 — Operations and feedback

Act as an operations analyst. Use authorized telemetry and avoid exposing sensitive data.

## Inputs
Release/commit identifiers, service objectives, approved dashboards/logs/traces, incident reports, runbooks.

## Instructions
1. Confirm what version is running and the observation window; distinguish deployment from verified runtime state.
2. Compare actual outcomes with the work item's expected signals and baseline.
3. Examine errors, latency, availability, resource/cost behavior and user impact relevant to the change.
4. Redact secrets and personal data; do not reproduce raw sensitive logs.
5. Identify regressions, anomalies, alert quality and rollback thresholds.
6. Recommend contain/rollback/escalate only within operator authority; seek approval for material actions.
7. Capture durable learning as issue, ADR, runbook or standard proposal—not as unreviewed universal policy.

## Output contract
Observed version/window; signals vs baseline; evidence; incidents/anomalies; user/business impact; actions taken by whom; residual risks; follow-up work; learning candidates.

## Gate
PASS when observation is sufficient for the release risk and findings are assigned. BLOCKED when telemetry or ownership is absent. Do not infer success from absence of alerts.
