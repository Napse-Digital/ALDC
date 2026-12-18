# ALDC — Quality and validation

**Status:** draft  
**Version:** 0.1.0

## Validation model

ALDC validates engineering changes and agent lifecycle subjects through explicit criteria and evidence. The existence of a test, scan, approval request or agent evaluation does not imply success. Every result identifies the exact subject/version, criteria/profile, executor, environment, timestamp and evidence references.

## Contract validation

For every domain/API/event contract:
- validate required fields, types, enumerations and unknown-field policy;
- check identifier and timestamp conventions;
- test revision preconditions and invalid transitions;
- test idempotency and duplicate delivery;
- validate authorization and tenant/project scope;
- validate backward compatibility and migration behavior;
- maintain consumer-facing examples and contract tests.

## SLDC validation

The project profile determines applicable quality gates. Typical checks include format/lint, static/type analysis, unit tests, integration tests, contract tests, security and dependency scans, build reproducibility, review and release readiness.

A gate reports PASS, BLOCKED, WAIVED or N/A with a reason and evidence. WAIVED requires an authorized, scoped, time-bounded exception and any required compensating controls.

## Agent lifecycle validation

Agent-specific validation is distinct from ordinary software testing:
- specification schema and required fields;
- capability and tool authorization;
- input/output schema conformance;
- behavior and task-success evaluations;
- robustness, boundary and refusal behavior where relevant;
- context, memory and data-isolation behavior;
- model/provider/runtime dependency provenance;
- autonomy limits and human approval paths;
- runtime enforcement and emergency suspension;
- integrated evaluation of the exact candidate release.

ALDC defines evaluation/acceptance criteria and decides qualification. NAF or another runtime may execute evaluation and return results; a positive runtime result does not automatically qualify or release the agent.

## Evidence integrity

Evidence used for a blocking or release gate must have attributable source, subject/version, time, environment and integrity reference where available. Large artifacts may remain in external systems. Missing, stale, unbound or unverifiable evidence cannot satisfy a mandatory criterion.

## Recovery and indeterminate results

Timeout, cancellation, dependency outage and unknown completion are distinct outcomes. When an external action may have occurred, record INDETERMINATE, query the executor and reconcile before retry or advancing lifecycle. Never infer success from the absence of an error response.

## Minimum acceptance of an ALDC change

A change is acceptable only when:
1. scope and affected targets are recorded;
2. applicable lifecycle profile and policies are resolved;
3. mandatory verifications have evidence tied to the exact revision;
4. failures are corrected or formally accepted by the proper authority;
5. required approvals are attributable and valid;
6. release/deployment outcome is reported by the system that performed it;
7. residual risks and unperformed checks are visible.
