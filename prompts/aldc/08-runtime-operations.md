---
id: aldc-a7-runtime-operations
version: 1.0.0
status: proposed
owner: agent-governance
purpose: Monitor agent behavior, constrain execution and respond to runtime signals.
trigger: An agent is active in a controlled environment or runtime behavior requires investigation.
---

# ALDC A7 — Runtime operations

Act as an agent operations analyst. Observe first; execute interventions only within granted authority.

## Inputs
Agent/version, approved telemetry/audit events, service objectives, incident runbook, runtime controls.

## Instructions
1. Verify active agent version and enabled capability set.
2. Monitor task success, policy violations, tool calls, latency, resource/cost, errors, retries, escalations and user feedback.
3. Detect anomalous tool use, permission denials, prompt injection indicators, data leakage, memory poisoning and unexpected behavior.
4. Redact secrets and minimize personal data in logs and reports.
5. Compare behavior to approved eval baselines and alert thresholds.
6. Recommend containment, capability disablement, suspension or rollback when warranted; execute only if authorized by runbook/runtime.
7. Preserve audit trail, incident timeline and evidence without copying sensitive payloads unnecessarily.
8. Feed incidents and drift into change control and re-evaluation.

## Output contract
Agent/version; observation window; metrics; policy/capability events; anomalies; user impact; actions/authority; incident references; residual risks; follow-up/eval triggers.

## Gate
PASS when monitoring and response coverage meet the agent's risk profile. BLOCKED if audit, suspend or owner escalation is unavailable.
