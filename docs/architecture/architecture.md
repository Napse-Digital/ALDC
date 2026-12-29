# ALDC — Architecture

**Status:** draft architectural baseline  
**Version:** 0.1.0

## System boundary

ALDC is the authoritative engineering control system. It owns engineering lifecycle state and coordinates work; it does not own the internal execution engine of every agent or the runtime of every managed product. Each consuming product remains authoritative over its domain, canonical data, tenants, users, permissions and business effects. ALDC approval/release never grants a product-domain permission.

    Napse organizational requirements
                  |
                  v
    +----------------------------------------+
    | ALDC                                   |
    | Domain & Core -> Policy / Authority    |
    | Lifecycle Engine -> Work Coordination |
    | Verification / Evidence / Audit        |
    | Adapters and Integration Interfaces    |
    +-------------+--------------------------+
                  |
          +-------+-------+
          |               |
          v               v
     Deep Agents       NAF / external systems
     engineering       agent foundation, runtimes,
     harness           SCM, CI, artifacts, deploy

The diagram is logical and does not prescribe a deployment topology.

## Internal components

### Domain and Core

Owns Project, Change, scope revisions, WorkUnits, engineering executions, lifecycle profiles, references, invariants and valid transitions. The detailed Change data model in the existing domain documentation remains the source of detailed Change semantics; this document does not introduce a competing model.

### Policy and Authority

Resolves applicable policy versions, principals, authority scopes, approvals, exceptions and obligations. It prevents agents or adapters from self-authorizing operations.

### Lifecycle Engine

Coordinates SLDC and agent-lifecycle profiles, gates, dependencies, interruption, resumption, retries, qualification, release and retirement. Shared lifecycle primitives are reused; domain-specific workflows and evidence requirements remain specialized.

### Engineering Harness Adapter

Uses Deep Agents as the selected engineering harness. The adapter translates ALDC WorkUnits and authorized context into harness operations and returns status, outputs, traces and evidence references. Internal details of Deep Agents do not become ALDC domain entities.

The ALDC orchestrator uses LangGraph. LangChain supplies abstractions and integration components. LangSmith is optional.

The Engineering Agent is an internal ALDC capability, not a Napse-Agents commercial portfolio product. Its code and runtime composition live with ALDC's engineering harness. It can operate on ALDC and other repositories only when those repositories are explicit, authorized targets of the relevant Change/WorkUnits; the same target-specific controls apply to self-modification. See [ADR-0009](decisions/ADR-0009-engineering-agent-execution-boundary.md).

### Verification, Evidence and Audit

Maintains evidence descriptors, provenance, verification results, approval decisions, qualification records and lifecycle history. Large outputs and traces may remain in their originating systems; ALDC stores stable references, integrity information and decisions made from them.

### Integration Adapters

Expose declared capabilities for NAF, SCM, CI/CD, artifact stores, deployment systems and other runtimes. An adapter cannot redefine domain authority or claim capabilities it does not implement.

## SLDC and agent lifecycle domains

SLDC is the software-engineering domain conducted under ALDC control. Its workflows include intake, discovery, architecture, contract definition, implementation, tests, security, review, release and operational handoff.

The agent lifecycle domain adds specialized engineering objects and controls: agent-specific specifications, identity references, capability requirements, autonomy, behavior, tools, context, memory, model/runtime dependencies, agent evaluation and activation.

The same Change may affect software, an agent, infrastructure and policy together. A unified Change does not force identical validation procedures across all affected domains.

## Boundary with NAF

NAF owns the agent meta-model and its technical/operational mechanisms. The consuming product and its responsible owners determine product-semantic intent and requirements. ALDC records and versions the immutable engineering revision, applies engineering criteria and governs its lifecycle.

| Concern | Product consumer | ALDC | NAF |
|---|---|---|---|
| Agent specification | Defines product intent, mission, responsibilities, data boundaries and expected domain effects | Records/versions the immutable engineering revision; applies engineering criteria and acceptance | Defines schema/meta-model, validates structure and exposes technical constraints |
| Product domain, canonical data, tenant membership and business permissions | Owns | Does not own or grant | Provides technical enforcement mechanisms, not domain permissions |
| Individual business-effect authorization | Decides whether the actor, tenant, resource, state and operation are permitted | Engineering release is not per-effect authorization | Verifies/enforces the product decision and applicable restrictions |
| Agent technical identity | Associates NAF identity with product context | References NAF-issued identity | Defines/provisions the technical identity mechanism |
| Canonical agent registry | Consumes product-relevant registration/status | Owns the authoritative agent record and its lifecycle associations | Does not maintain a competing registry of record |
| Lifecycle | Consumes release/qualification status | Owns lifecycle record, qualification, approval and release | Reports operational facts; does not change ALDC lifecycle state |
| Runtime configuration | Supplies product-specific requirements and constraints | Defines required outcomes and engineering constraints | Determines and materializes runtime configuration |
| Evaluation | Defines product success conditions and representative domain cases | Defines criteria, thresholds and acceptance decision | Provides evaluation execution and operational results |

The phrase **operational state** must be qualified. ALDC owns engineering/lifecycle state; NAF or the selected runtime owns execution, health and availability state. These states are correlated, not merged.

## Authority flow for an agent

1. The consuming product and its responsible owners define the agent's product intent, mission, responsibilities, data boundaries and expected domain effects.
2. ALDC records and versions the immutable engineering revision, applies engineering criteria and controls qualification/release.
3. The specification is validated against NAF meta-model and schemas.
4. NAF allocates or resolves technical agent identity and registers the implementation/runtime binding.
5. NAF materializes runtime configuration within requirements and constraints supplied by the product, ALDC and Napse.
6. NAF executes technical evaluation plans and returns results and evidence references.
7. ALDC verifies evidence against its criteria, records qualification and obtains required approvals.
8. ALDC authorizes release or activation. NAF/runtime performs the operational action and reports the outcome.
9. ALDC records lifecycle decisions; NAF/runtime continues to report operational state.

## Trust and enforcement boundaries

- The model or prompt is not a security boundary.
- ALDC authorizes lifecycle operations and records who may request them; this authority is not a grant to perform business operations inside a product.
- The consuming product authorizes domain-specific effects against its users, tenants, resources and state.
- NAF, the harness, adapters and effectful tools provide technical enforcement points for the verified product decision and applicable Napse/engineering restrictions; they do not become the product's permission authority.
- If the product's authorization decision cannot be verified at the effect boundary, the operation fails closed.
- Every external event is authenticated, correlated and validated before it can update ALDC state.
- Unknown or timed-out results are indeterminate until reconciled.
- Release authorization is not evidence that deployment completed.
- Human approval is an attributable decision, not a free-form text assertion.

## Architectural invariants

1. One authoritative ALDC lifecycle record per managed lifecycle subject/version.
2. NAF provides the technical identity mechanism; ALDC owns the canonical agent registry and registration record.
3. Runtime state and lifecycle state remain separate.
4. Specifications are schema-validated and versioned.
5. Adapters declare capabilities and failure semantics.
6. Evidence references identify the exact version, environment and source.
7. State transitions require authority and expected revision checks.
8. The ALDC core remains independent of managed-project technology choices.

## Deployment topology

A modular monolith is a valid initial deployment. Separate services are justified only by scale, isolation, availability, security or integration needs. The contract does not mandate a database, queue, workflow persistence engine or cloud provider.


## NAF agent-foundation client adapter — CHG-0002

ALDC contains an outbound NAF infrastructure adapter for technical identity provisioning/lookup, specification validation, runtime-binding registration and technical evaluation requests. It is injected outside the domain core and uses the public NAF HTTP contract. The adapter obtains a service token per request, binds every call to a correlation ID, requires idempotency keys on mutating POSTs, bounds HTTPS transport and does not follow redirects.

A failed or timed-out mutating POST is indeterminate, not an automatic retry. The same idempotency key and request fingerprint must be used when reconciling. NAF technical objects/results are recorded as references and evidence; they do not themselves change ALDC qualification, approval or release.

This is a client implementation against the OpenAPI contract, not a live connection: NAF does not yet publish deployed handlers/composition root. End-to-end verification requires deployment of both sides and staging evidence.
