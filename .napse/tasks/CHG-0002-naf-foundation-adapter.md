# CHG-0002 — NAF agent-foundation integration adapter

**Status:** in_progress — tests-first adapter contract opened  
**Repository:** Napse-Digital/ALDC  
**Branch:** feat/CHG-0002-naf-foundation-adapter  
**Related NAF work:** Napse-Digital/napse-agent-framework / CHG-0009

## Objective

Implement ALDC's outbound adapter to NAF's published agent-foundation contract. ALDC remains the canonical registry/lifecycle authority and determines agent-specific specification values. NAF remains the authority for technical AgentIdentity, schema validation, RuntimeBinding and technical evaluation execution.

## Included operations

- Create/provision a NAF technical AgentIdentity and link the ALDC canonical subject reference.
- Submit ALDC-authored specification values for NAF structural/technical validation.
- Register a NAF RuntimeBinding for the exact NAF-issued agent identity.
- Request a technical NAF evaluation and return its run/evidence references to ALDC.
- Read a NAF identity by its opaque technical identifier.
- Authenticate each call using a freshly obtained service access token for the configured NAF audience.
- Use idempotency keys for effectful POSTs and correlation IDs for all operations.
- Never retry a timed-out or transport-failed POST automatically; return an indeterminate integration result carrying the idempotency/correlation references.
- Keep transport/client details outside the ALDC domain core. Use injectable transport and token-provider ports.

## Authority invariants

- The adapter does not create or mutate the ALDC canonical agent registry or lifecycle record.
- The adapter does not decide whether an agent is qualified, approved, released or active.
- A NAF identity, valid specification, runtime binding or completed evaluation is not an ALDC lifecycle approval.
- ALDC's service token authenticates the integration service; caller-supplied requested_by metadata is attribution only and must not override authenticated identity at NAF.
- This adapter does not translate an ALDC approval into NAF PolicyAuthority.ALDC effect grants. Such grants require an explicit exact-scope capability delegation contract, not inference from a Change/Release approval.
- No token, client secret or provider credential is persisted or written to ALDC domain objects.

## Failure semantics

- 401/403: authentication/authorization failure.
- 404: technical identity or requested resource not found.
- 409: idempotency or version conflict.
- Validation 4xx: NAF rejected the input contract.
- 5xx/timeout/connection loss after an effectful POST: indeterminate; operator/application must reconcile using the same idempotency key before retry.
- Malformed success payload: protocol error; never fabricate an identity/binding/evaluation.

## Acceptance

- [ ] Adapter tests committed before implementation.
- [ ] HTTPS-only base URL, bounded response size and timeout.
- [ ] Token provider called per request; bearer token never cached or included in errors.
- [ ] Identity create, identity read, spec validate, binding register and evaluation request map to NAF's documented paths and schemas.
- [ ] Effectful POSTs require idempotency key and correlation ID.
- [ ] No automatic retry; timeout after effectful POST returns indeterminate.
- [ ] Response payloads are validated before returning typed records.
- [ ] NAF API contract documents bearer auth and idempotency/correlation headers.
- [ ] Existing ALDC tests and library validation pass.
- [ ] Documentation records that NAF's current OpenAPI is a contract projection; no deployed NAF HTTP server is claimed by this adapter.
