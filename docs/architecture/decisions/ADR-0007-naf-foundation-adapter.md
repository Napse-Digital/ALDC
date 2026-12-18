# ADR-0007 — ALDC outbound adapter for the NAF agent foundation

**Status:** accepted as integration boundary; client implementation in PR #11  
**Date:** 2026-12-18

## Context

ALDC determines agent-specific specification values and owns the canonical agent registry and lifecycle. NAF owns the reusable agent meta-model/schema, technical identity mechanism, runtime binding and technical evaluation execution. The systems need an integration adapter without merging their domains or introducing NAF transport dependencies into the ALDC core.

## Decision

1. Implement NAF integration as an ALDC infrastructure adapter injected at application boundaries. The domain core remains independent of NAF SDKs, HTTP clients and token providers.
2. The adapter provisions and reads NAF AgentIdentity, submits specification values for NAF validation, registers RuntimeBinding and requests NAF EvaluationRun.
3. Every call obtains a service access token for the configured NAF audience through an injected provider. Tokens are not cached or persisted by the adapter.
4. Use HTTPS, bounded timeout/response size, no redirects, correlation IDs on every request and idempotency keys on mutating POSTs.
5. Never automatically retry a mutating POST after timeout, connection loss, redirect or server error. Return an indeterminate outcome with the original idempotency/correlation references.
6. Validate response envelopes and resource identity before returning typed adapter results. Do not fabricate technical identity, binding or evaluation references.
7. The adapter does not write ALDC lifecycle state, qualify agents, approve release, or turn a technical evaluation into an ALDC acceptance decision.
8. The adapter does not transform lifecycle approvals into NAF PolicyAuthority.ALDC grants. Runtime delegation needs an explicit exact-scope domain contract and separate authorized flow.

## Consequences and limitations

- ALDC remains the authoritative canonical registry/lifecycle owner; NAF remains technical identity/schema/runtime-binding/evaluation owner.
- An invalid NAF specification validation is returned as a typed technical result so ALDC can decide whether to revise the specification.
- NAF operation timeouts may leave externally committed but unobserved results. The adapter exposes indeterminate rather than retrying blindly.
- NAF OpenAPI is currently a contract projection only. The PR does not create a NAF HTTP server or claim a live end-to-end connection.
- Production token issuance, IdP claim mapping, secret storage/rotation, actual service credentials, NAF HTTP deployment and staging integration evidence remain deployment tasks.
