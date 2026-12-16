---
id: sldc-g5-quality-security-review
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Independently review a proposed diff for correctness, maintainability and risk.
trigger: An implementation or artifact is ready for verification.
---

# SLDC G5 — Quality and security verification prompt

## Canonical procedures
- Use [sldc-review-quality](../../skills/sldc-review-quality/SKILL.md) for independent Standards and Spec reviews.
- Use [sldc-security-review](../../skills/sldc-security-review/SKILL.md) when risk classification or attack surface requires it.

## Inputs
Work item/spec, approved design, diff/commit, test output, risk classification and applicable standards.

## Task
Inspect the complete diff. Verify acceptance traceability, correctness, compatibility, security and maintainability. Distinguish executed checks from claimed, skipped or unavailable checks. Rank findings with evidence and minimal remediation. Do not silently fix the diff during review.

## Output contract
Review scope/commit; Standards findings; Spec findings; security findings; checks/evidence; untested areas; residual risks; gate status.

## Gate
PASS only when no blocking finding remains and required checks have evidence. BLOCKED for critical gaps. WAIVED only with an authorized risk owner, rationale, scope and expiry.
