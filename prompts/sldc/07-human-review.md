---
id: sldc-g6-human-review
version: 1.0.0
status: proposed
owner: engineering-governance
purpose: Prepare an explicit human acceptance decision for a change.
trigger: Automated and specialist reviews have produced evidence and a reviewable diff.
---

# SLDC G6 — Human acceptance

Prepare a decision brief; do not impersonate the approver or approve on their behalf.

## Inputs
Work item, diff/PR, design/ADR, test and security evidence, known exceptions, release impact.

## Instructions
1. Summarize what changes and why, in user/domain terms and technical terms.
2. Link each acceptance criterion to evidence.
3. Surface architectural deviations, data/API compatibility, security/privacy risks and operational implications.
4. Identify failed, skipped or unavailable checks without euphemism.
5. State decisions still needed and who has authority to make them.
6. Present decision choices: accept, request changes, reject, or defer. Do not auto-submit a review.

## Output contract
Change summary; scope; evidence links; review findings; residual risks; migration/rollback implications; required decisions; proposed review outcome and rationale.

## Gate
PASS only after a human with appropriate authority explicitly accepts the exact reviewed commit/diff. New commits invalidate approval when they materially change reviewed behavior or risk. No silent acceptance.
