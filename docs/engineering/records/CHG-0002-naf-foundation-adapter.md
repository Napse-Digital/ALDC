> Archived from `.napse/tasks/` on 2026-12-28. Historical execution/acceptance record; not a canonical ALDC Change or WorkUnit. The normative Change definition and current roadmap remain under `docs/engineering/`.

> **Authority reconciliation (2026-12-28):** This historical record retains the specification-authoring language used at execution time. That framing is superseded for current work: product owners define product-semantic requirements and domain permissions; ALDC records/version-controls the immutable engineering revision and owns lifecycle; NAF defines and validates the technical schema. ALDC approval/release is not authorization for an individual business effect.

# CHG-0002 — NAF agent-foundation integration adapter

**Status:** done — merged in PR #11; post-merge CI passed  
**Repository:** Napse-Digital/ALDC  
**PR:** https://github.com/Napse-Digital/ALDC/pull/11  
**Merge commit:** a4a31623d8367a607f1df9454bfa39ad80044b8c  
**Related NAF work:** Napse-Digital/napse-agent-framework / CHG-0009

## Objective

Implement ALDC's outbound adapter to NAF's published agent-foundation contract. ALDC remains the canonical registry/lifecycle authority and determines agent-specific specification values. NAF remains the authority for technical AgentIdentity, schema validation, RuntimeBinding and technical evaluation execution.

## Delivered

- Outbound client provisions and reads NAF technical AgentIdentity, associates the opaque ALDC subject reference, validates ALDC-authored specification values, registers RuntimeBinding and requests EvaluationRun.
- Typed adapter response objects and explicit error taxonomy for authentication, not found, conflict, validation, dependency unavailability, protocol error and indeterminate mutation outcome.
- Injected token provider supplies a fresh audience-specific service access token for every request; the adapter does not cache bearer tokens or persist credentials.
- HTTPS-only origin, no redirects, bounded timeout/response size, strict JSON request/response checks and exact agent-ID binding on binding/evaluation responses.
- Correlation IDs on every call and required idempotency keys on effectful POSTs.
- No automatic retry after transport failure, redirect or 5xx on a mutating POST; the adapter raises an indeterminate outcome carrying the original idempotency/correlation references.
- Adapter is exported from aldc.adapters and remains outside aldc.core.

## Authority invariants

- The adapter does not create or mutate the ALDC canonical registry or lifecycle record.
- The adapter does not qualify agents, approve release or change lifecycle status.
- A NAF identity, valid schema, registered runtime binding or completed technical evaluation is not ALDC lifecycle approval.
- requested_by is attribution metadata only; NAF must derive authenticated actor/tenant/role from the bearer principal.
- No lifecycle approval is translated into NAF PolicyAuthority.ALDC effect grants. Such grants require a future exact-scope capability-delegation contract.
- ALDC core remains independent of NAF SDKs/HTTP dependencies.

## Acceptance evidence

- [x] Tests-first RED: initial PR CI [50215160658](https://github.com/Napse-Digital/ALDC/actions/runs/50215160658) failed because the adapter module did not yet exist; the 40 previous tests passed.
- [x] HTTPS-only base URL, bounded response size and timeout are tested.
- [x] Fresh token-provider invocation per request; no token caching or token leakage in surfaced errors.
- [x] Identity create/read, specification validation, binding registration and evaluation request paths and schemas tested.
- [x] Effectful POSTs require idempotency and correlation headers.
- [x] Timeout/transport failure, redirect and 5xx handling are indeterminate; no automatic retry is performed.
- [x] Success payloads are structurally validated before typed results are returned.
- [x] NAF OpenAPI projection documents bearer authentication and required idempotency/correlation headers.
- [x] Latest PR CI [50216794298](https://github.com/Napse-Digital/ALDC/actions/runs/50216794298) passed 52 tests.
- [x] Post-merge main CI [50217069713](https://github.com/Napse-Digital/ALDC/actions/runs/50217069713) passed 52 tests and repository validation.
- [x] ADR-0007, architecture and interface-contract documentation record the boundary.
- [x] PR #11 merged as a4a31623d8367a607f1df9454bfa39ad80044b8c; feature branch removed automatically.

## Integration limitation

At the time CHG-0002 was merged, NAF provided only the OpenAPI contract projection. NAF FastAPI composition is now implemented as an in-process reference application and merged in [PR #13](https://github.com/Napse-Digital/napse-agent-framework/pull/13), merge commit `dc65c4db8ad7d88d81a574dcee5327f21cd27bf1`; it is not a deployed service. CHG-0002 remains the outbound client slice and does not claim a live ALDC → NAF network connection. End-to-end network verification still requires configured issuer/audience/JWKS/claims, service credentials and a staging endpoint.

## Unresolved decisions

- Napse IdP/service principal, claims and credentials must be supplied by deployment ownership.
- A future exact-scope capability-delegation contract is required before ALDC approvals can authorize NAF runtime effects.
- P1 human maintainer acceptance remains pending; this adapter is infrastructure work and does not unblock the ALDC domain lifecycle phase by itself.


## Follow-up status — NAF HTTP composition (2026-12-18)

NAF selected FastAPI and merged the HTTP reference composition in [PR #13](https://github.com/Napse-Digital/napse-agent-framework/pull/13), merge commit `dc65c4db8ad7d88d81a574dcee5327f21cd27bf1`. The reference app supports the adapter's six HTTP route operations and derives tenant/role context from verified OIDC claims. CHG-0002 remains **done** as the outbound adapter implementation. An optional integration harness exists at `tests/test_naf_fastapi_integration.py`; it imports the actual ALDC adapter and NAF FastAPI app when NAF is installed in the same Python environment. The normal ALDC CI intentionally does not install the separate NAF repository package, so this harness is skipped there. To run from the ALDC repository root with NAF checked out as a sibling directory: `python -m pip install -e ../napse-agent-framework[test]`, then `python -m unittest discover -s tests -p 'test_naf_fastapi_integration.py' -v`. (The `tests/` folder is not a Python package, so `unittest` module-path invocation is not valid.) This cross-repository test has not yet been executed in a combined checkout, so the integration acceptance criterion remains open. No staging or production connectivity is claimed.
