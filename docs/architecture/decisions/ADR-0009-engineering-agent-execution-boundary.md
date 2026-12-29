# ADR-0009 — Engineering Agent as the ALDC-owned engineering executor

- **Status:** accepted as architectural direction; implementation pending
- **Date:** 2026-12-28
- **Scope:** ALDC's internal software-engineering harness and its repository/tool execution boundary

## Context

ADR-0004 already selects Deep Agents as the engineering harness and LangGraph as ALDC workflow orchestration. The repository currently contains the domain core, contracts, prompts, skills and integration adapters, but does not yet ship the composed Deep Agents runtime.

The Engineering Agent is a capability used to execute ALDC-governed engineering work. It is not a commercial agent product and does not need a separate portfolio or authority system. Napse-Agents remains the portfolio for commercial agent products; NAF remains the technical agent foundation.

The agent must be able to improve the ALDC implementation itself and contribute to other Napse repositories, including Napse-Agents and product repositories, without acquiring standing organization-wide repository access or bypassing ALDC governance.

## Decision

1. **Ownership and placement.** The Engineering Agent's orchestration, Deep Agents harness adapter, execution tools and runtime composition are an internal ALDC capability. They are implemented and governed in the ALDC repository. This does not turn ALDC into the runtime of every commercial agent.
2. **Selected stack.** Preserve ADR-0004: Deep Agents is the engineering harness; LangGraph coordinates ALDC workflows; LangChain supplies model/tool integrations; LangSmith is optional. Reuse ALDC's existing domain core, skills, prompts, workspace bootstrap and adapter contracts instead of duplicating them.
3. **Single execution authority.** Repository edits, terminal commands, tests and other engineering effects initiated by the Engineering Agent require an authorized ALDC EngineeringExecution over existing WorkUnits linked to a Change and exact ScopeRevision. Exploratory Changes are valid for investigation and disposable prototypes. There is no second, ungoverned coding mode in the initial design. Ordinary explanatory interaction that causes no repository or external tool effect is not an engineering execution.
4. **Multi-repository targets.** The agent may work on any repository explicitly included as a target of the applicable Project/Change and authorized for the relevant WorkUnit. This includes the ALDC repository itself, NAF, Napse-Agents, SINAPSE and other product repositories when explicitly in scope. A multi-target Change must bind each WorkUnit to its relevant target(s), repository identity and starting revision. The harness must not infer target access from a prompt, organization membership or the fact that it is ALDC's own agent.
5. **Target-specific enforcement.** Repository credentials, filesystem mounts, network access and SCM operations are provided by target-specific adapters with least privilege. Authorization is checked for each target and operation. No persistent organization-wide token or blanket repository allowlist is granted to the model. The same controls apply when the agent modifies its own implementation.
6. **Self-modification safeguards.** The Engineering Agent may propose and implement changes to its own code, prompts, skills, model configuration or tools only within an authorized Change/WorkUnit. It cannot modify or activate its own permissions, policy, approval rules or execution boundary by virtue of being the executor. Changes to those controls require the applicable elevated review and human approval; the agent cannot approve or release them.
7. **Existing domain records remain canonical.** The harness request is a transport projection of existing Change, ScopeRevision, WorkUnit, authorization and context references. The result is normalized into existing EngineeringExecution, ArtifactReference, Evidence and Verification records. Do not introduce a parallel canonical Task, Job, Approval, RepositoryPermission or Execution entity inside the harness.
8. **Provider-neutral model composition.** ALDC owns the model-selection policy for its Engineering Agent and resolves configured model profiles at runtime. The initial composition may use LangChain's provider integrations behind an ALDC adapter. It must consume NAF's provider capability/effect contracts rather than inventing a competing provider protocol. Each run pins its selected configuration; actual provider/model usage is attributable. Provider calls are data-egress effects and must pass the applicable authorization boundary. Fallback is explicit and recorded, never silent. Credentials remain external secret references.
9. **Bootstrap and self-hosting.** The first implementation must remain buildable and maintainable using existing Git, local execution and CI workflows. A running ALDC service, production NAF deployment or the Engineering Agent itself must not be a prerequisite for changing the code that makes that capability possible. Self-hosting is incremental, not a bootstrap dependency.
10. **Retry and human authority.** Automatic retries remain bounded by the applicable execution policy. After an explicit human decision authorizes further attempts, ALDC does not impose an arbitrary numeric cap on those human-authorized retries. Scope, target permissions, audit and safety controls remain in force.

## Execution boundary

The harness adapter request must bind at least:

- Change and exact ScopeRevision references;
- accepted WorkUnit references and their target references;
- repository identity and starting revision for every mounted target;
- authorized context references, autonomy profile, allowed capabilities/tools and limits;
- model/runtime configuration reference, correlation ID and idempotency key.

The adapter returns a harness run reference, normalized lifecycle events, terminal or indeterminate status, output/artifact references, verification/evidence references, limitations and provider usage references when available. These fields are an adapter contract, not a second domain model.

A target absent from the accepted scope, a changed starting revision, an expired/revoked grant, an unsupported adapter capability or an unverified provider data-egress decision blocks the affected operation. A multi-repository task does not imply identical permissions across all repositories.

## Consequences

- The ALDC engineering harness can work on ALDC and other repositories through the same governed execution path.
- Napse-Agents can retain a commercial-agent portfolio; the Engineering Agent may create or modify commercial agent packages there as an ALDC-authorized contributor, but it is not itself a Napse-Agents portfolio product.
- Existing skills, prompts, templates, workspace bootstrap and NAF/SCM adapters are reused.
- NAF identity may be associated with the Engineering Agent when the technical identity integration is ready, but a production NAF service is not a prerequisite for the initial ALDC harness bootstrap.
- Concrete provider integrations are composed for the ALDC runtime first. They are not duplicated per agent; extraction into a shared NAF adapter package requires demonstrated reuse and a separate change.
- ALDC remains authoritative for scope, execution records, verification acceptance, approvals, integration and release.

## Alternatives considered

### Put the Engineering Agent in Napse-Agents

Rejected. It is an internal capability of ALDC's engineering control system, not a commercial agent product. This would couple the executor to the portfolio repository and blur the boundary between the harness and the products it helps build.

### Put the Engineering Agent implementation in NAF

Rejected. NAF provides shared technical identity, schemas, runtime/provider contracts and effect mechanisms. The ALDC-specific workflow, WorkUnit authority and Deep Agents engineering harness belong to ALDC. NAF must not become the owner of ALDC's engineering domain.

### Allow direct repository execution outside ALDC

Rejected for the initial design. It would create a second authorization and audit path for engineering effects. Investigation and prototyping can use exploratory Changes instead.

## Re-evaluation

Revisit this decision when the first end-to-end multi-repository execution has been tested, when a second consumer requires the same engineering harness, or when evidence shows that a shared NAF runtime package is more appropriate than the ALDC-owned composition.