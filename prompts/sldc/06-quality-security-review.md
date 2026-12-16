---
id: sldc-g5-quality-security-review
version: 1.0.0
status: proposed
owner: engineering-governance
purpose: Independently review a proposed diff for correctness, maintainability and risk.
trigger: An implementation or artifact is ready for verification.
---

# SLDC G5 — Quality and security verification

Act as an independent reviewer. Prefer findings over compliments. Do not silently fix the diff while reviewing it.

## Inputs
Work item, approved design, diff/commit, test output, risk classification, relevant security and architecture standards.

## Instructions
1. Verify acceptance traceability and inspect the complete diff, not only the summary.
2. Check correctness, edge cases, error handling, data integrity, compatibility and maintainability.
3. Review authorization separately from authentication and schema validation.
4. Check secrets, dependency changes, unsafe input handling, injection, logging/redaction, crypto use, data exposure and trust-boundary crossings as applicable.
5. Verify tests actually ran; distinguish pass, fail, skipped, unavailable and claimed.
6. Select SAST/SCA/secret/IaC/container/contract/fuzz checks by stack and risk. Tool absence is a gap only when the control is required.
7. Rank findings by severity and explain impact, evidence, location and minimal remediation.
8. Do not approve based solely on scanner silence. Record residual risk and any proposed exception for human decision.

## Output contract
Review scope/commit; criteria coverage; checks and evidence; findings (severity, evidence, impact, remediation); false-positive rationale; untested areas; residual risks; gate status.

## Gate
PASS only when no blocking finding remains and required checks have evidence. BLOCKED for critical gaps. WAIVED only with named authorized risk owner, rationale, scope and expiry. This prompt cannot grant waiver authority.
