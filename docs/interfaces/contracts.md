# ALDC — Interface and domain contracts

**Version:** 0.1.0  
**Status:** draft; not yet frozen as an executable API contract.

This document is the entry point for ALDC contracts. Detailed domain decisions already exist in the repository's Change data model, architecture, workflow, operating model, security lifecycle and delivery operations documents. This contract consolidates their boundaries and maps them to the initial API description in api/openapi.yaml.

## Contract principles

- Domain objects use opaque identifiers; consumers must not infer meaning from identifier formats.
- Every mutable aggregate exposes a revision or equivalent concurrency token.
- Every effectful command identifies principal, scope, correlation and idempotency key.
- Timestamps use RFC 3339 UTC.
- External references identify provider, resource type, stable locator and version/digest where available.
- Events are versioned, attributable and safe for duplicate/out-of-order delivery.
- Missing evidence is not a passing result.
- An operation timeout after dispatch is indeterminate until reconciled.

## Core domain

| Object | Meaning | Authority |
|---|---|---|
| Project | Persistent engineering context, owner, targets and lifecycle profile | ALDC |
| Change | Coherent controlled engineering change; central unit of governance | ALDC |
| ScopeRevision | Immutable revision of included/excluded scope and affected targets | ALDC |
| WorkUnit | Bounded piece of engineering work with inputs, outputs and completion criteria | ALDC |
| EngineeringExecution | One attempt to execute authorized WorkUnits through a harness or adapter | ALDC records; executor reports facts |
| ArtifactReference | Stable reference to code, document, package, build or other external artifact | ALDC records; source system owns bytes |
| Evidence | Attributable fact supporting a requirement or outcome | ALDC records and validates provenance |
| Verification | Result of checking evidence against explicit criteria | ALDC |
| Approval | Attributable authority decision for a subject and scope | ALDC records; configured authority decides |
| Qualification | Decision that a subject meets a named profile for a specified use | ALDC |
| Release | Versioned authorization to make a qualified subject available or active | ALDC |

The detailed Change aggregate, context facts, policy evaluation, authority decisions and associated invariants remain defined in the existing domain data model. This document must not define a parallel Change schema.

## Agent engineering boundary

An agent's identity and specification have two related authorities:

- The consuming product and its responsible owners define agent-specific semantic intent, requirements, domain data boundaries and expected business effects.
- NAF defines the agent meta-model, identity mechanism, schema and structural validation.
- ALDC records and versions the immutable engineering revision, applies engineering criteria, stores the approved engineering version and governs its lifecycle; it does not originate product intent or grant product-domain permissions.

ALDC stores the canonical agent registration record, including the NAF-issued technical identity, specification/version references and lifecycle associations. NAF owns runtime binding/configuration, execution/session state and operational health, but does not become a competing registry of record. Do not merge lifecycle state with runtime state.

The agent-specific specification may include mission, responsibilities, expected capabilities, behavior, autonomy limits, input/output contracts, required tools/integrations and evaluation/acceptance criteria. The consuming product and its responsible owners define the semantic values and requirements. ALDC records and versions the immutable engineering revision and determines engineering acceptance; NAF defines the schema and validates compatibility.

### Agent version transition and checkpoint recovery

Each project-specific agent registration has one current approved version. Each AgentVersionReference carries both a declared semantic specification_version and an immutable Git version_ref containing the repository, full commit SHA, repository-relative specification path and specification digest. The semantic label describes the specification release; it is not a unique artifact identity. Two commits with the same semantic label remain different versions. The project Git repository remains the source of truth for specification bytes and prior versions; ALDC does not maintain a separate artifact archive.

A version update or rollback follows one controlled sequence:

1. ALDC begins a transition with a reason (`update` or `rollback`), source version, target Git version and requesting human. The current version pointer remains unchanged, but execution admission for that agent is disabled while the transition is active.
2. NAF/runtime closes admission for the exact agent/tenant/source version, interrupts every execution already running against it, and returns a quiescence receipt. The receipt must match the agent, source semantic specification_version, immutable source version_ref and ALDC transition; confirm admission closed and zero remaining running executions; and provide one checkpoint per execution observed as running, with both version identifiers bound to the checkpoint.
3. ALDC records the interruption cause and checkpoint descriptors, then permits formal human approval. The author and approver may be the same person.
4. ALDC activates the target version only after approval. This is the point at which the single current-version pointer changes and new execution admission can reopen.

An absent, stale, partial or mismatched quiescence receipt blocks approval and activation. An unresolved transition leaves the agent unavailable rather than silently allowing old-version execution to continue.

ALDC retains interruption cause, transition attribution and opaque checkpoint descriptors. It does not retain a full version, approval or rollback history. Checkpoint bytes and runtime-specific state remain in the NAF/runtime checkpoint store.

Activation returns only unresumed checkpoints whose source semantic specification_version and immutable version_ref both equal the newly active version. This supports rollback or reverting an update: a v1 checkpoint can resume after v1 is restored, but it cannot resume under v2. Cross-version checkpoint migration is outside this contract. A new version transition is blocked while checkpoints for the current active version remain pending resumption, preserving correlation with the activation that selected them.

A checkpoint includes references to external effects whose outcomes were unresolved at interruption. NAF must reconcile every such effect to a confirmed terminal outcome before resuming. A confirmed completed effect must not be replayed. External effects that completed before interruption remain completed; no automatic compensation is performed.

The ALDC pure domain model consumes ALDC-owned receipt value objects. Its core does not import NAF SDK or HTTP types; the infrastructure adapter is responsible for mapping and validating NAF's versioned runtime contract.

## Lifecycle semantics

The current Change model uses the default state vocabulary:
- planned
- pending
- running
- blocked
- completed
- failed
- cancelled

The applicable regime and policy define valid transitions. A Change may expose partial deliveries but must not be closed as partially completed while required work remains.

Verification result, approval decision, qualification decision, release authorization and deployment outcome are separate records. Do not collapse them into one status field.

## Logical commands

The following commands define domain intent; an implementation may expose them through REST, events, CLI or internal application services.

### Project and Change
- create/read/update project;
- create Change and new ScopeRevision;
- accept, block, resume, complete, fail or cancel a Change under authorized transitions;
- read Change and its history.

### Work and execution
- propose and accept a work plan;
- create/update WorkUnits;
- dispatch, inspect, cancel and reconcile EngineeringExecutions;
- attach ArtifactReferences and Evidence.

### Verification and governance
- run or record Verification;
- request and record Approval;
- evaluate Qualification;
- authorize, revoke and inspect Release.

### Agent lifecycle
- create the canonical agent registry/lifecycle record referencing a NAF-issued technical identity;
- submit specification values for NAF schema validation;
- request NAF-side evaluation;
- record NAF operational events;
- qualify an agent version;
- begin a version update or rollback, blocking execution admission for the transition;
- accept a NAF quiescence receipt and record interruption cause/checkpoint references;
- formally approve and activate the target Git version only after quiescence;
- issue resume directives only for unresumed checkpoints whose exact semantic version and immutable source ref are both active again;
- reconcile lifecycle state with runtime state;
- suspend, reactivate or retire an agent under the applicable lifecycle rules.

## Event envelope

An event includes event_id, event_type, event_version, occurred_at, source, subject_ref, correlation_id, optional causation_id and payload. Integrity metadata or an authenticated transport must establish provenance. Consumers must validate source, schema, scope and freshness before updating lifecycle state. Events are facts, not unrestricted commands.

## Error and concurrency semantics

Standard error categories:
- VALIDATION_ERROR: malformed or semantically invalid input.
- NOT_FOUND: subject does not exist or is not visible in caller scope.
- CONFLICT: revision mismatch or invalid state transition.
- FORBIDDEN: principal lacks required authority.
- POLICY_BLOCKED: applicable policy prevents operation.
- PRECONDITION_FAILED: required evidence or prior state is missing.
- RATE_LIMITED: operation quota exceeded.
- DEPENDENCY_UNAVAILABLE: external executor or adapter unavailable.
- INDETERMINATE: effect may have occurred; reconcile before retrying.

A repeated idempotency key with the same principal and request fingerprint must not duplicate the effect. A repeated key with a different fingerprint must be rejected.

## API and compatibility

The OpenAPI document is an initial HTTP projection of logical commands, not the only interface. REST, CLI, event consumers and UI must share domain semantics and authorization rules.

API evolution should be additive within a major version where practical. Breaking changes require a new major version or explicit compatibility window, migration guidance and consumer impact analysis.

## Conformance status

All contracts in this folder are drafts until schemas, tests, adapters and authority policies are reviewed. Publication in Git does not itself authorize production use.


## Detailed entity contracts

### Project

A Project is the persistent engineering context. Its minimum conceptual attributes are project_id, name, project_type, owner_ref, lifecycle_profile_ref, target/repository references, status, created_at, updated_at and revision. Project type is classification, not lifecycle policy. The selected Lifecycle Profile determines applicable phases and gates.

### Change and scope

Change is the central unit of engineering governance. The existing detailed Change data model remains authoritative for its aggregate and context/policy structures. A Change has an opaque identity, project association, regime, intent, lifecycle state, targets, current scope revision, owner/creator, timestamps and revision.

Scope changes are represented by immutable ScopeRevision records, not silent mutation of an accepted scope. Each revision identifies included/excluded scope, affected components/targets, dependencies, acceptance criteria, provenance and authoring rationale. Evidence and approvals must point to the exact scope revision they evaluated.

The current state vocabulary is planned, pending, running, blocked, completed, failed and cancelled. Allowed transitions depend on regime, policy and current revision. A Change can show partial outputs but cannot be closed while required work remains.

### WorkUnit

A WorkUnit is a bounded and verifiable unit of engineering work linked to a Change. It contains:
- work_unit_id and owning change_id;
- objective and bounded scope;
- dependencies and prerequisite references;
- input/context references;
- expected artifact/output references;
- completion and verification criteria;
- execution constraints, autonomy profile and allowed capabilities;
- status, revision and provenance.

A WorkUnit may be assigned to an agent, human or external executor. The contract does not assume every unit is executed by an agent. A proposed plan is not executable until accepted by the authority required by the applicable profile.

### EngineeringExecution

EngineeringExecution represents one attempt by an identified harness, agent or executor to perform one or more authorized WorkUnits. It includes execution_id, change/work-unit references, executor and harness references, attempt lineage, request fingerprint, idempotency/correlation identifiers, requested limits, start/end times, status, artifact/evidence references and failure/indeterminate details.

Execution facts are reported by the executor. ALDC owns the engineering execution record and lifecycle correlation, but must not fabricate a completion result when an executor is unavailable. Retry creates a related attempt; it must not erase prior failed or indeterminate attempts.

### ArtifactReference and Evidence

ArtifactReference identifies an artifact stored by its source system. Minimum semantics include provider, resource type, stable locator, version/revision, digest when available, media type, producer and creation time. ALDC does not need to own the bytes to own the engineering reference and provenance.

Evidence is a sourced observation supporting a claim or criterion. It identifies evidence_id, evidence_type, subject/version/scope, source/producer, observed_at, recorded_at, environment, digest or integrity reference, and metadata. Evidence without provenance or a link to the evaluated subject cannot satisfy a mandatory gate.

### Verification

Verification evaluates one or more criteria against an explicit evidence set and subject revision. It records verifier identity, verification profile/version, criterion-level results, overall outcome, evidence references, timestamp and limitations. Outcomes must distinguish pass, fail, blocked and indeterminate. An assessment generated by an agent is not automatically an accepted verification; ALDC applies the verifier/authority rules of the profile.

### Approval and authority decision

An Approval is an attributable decision by an authorized principal for a specific subject, version and scope. It records authority_ref, decision, rationale, decided_at, conditions, expiry and evidence reviewed. Decisions include approved, rejected and conditional. Approval cannot be inferred from a merge, successful test, model output or absence of objection.

### Qualification and release

Qualification evaluates whether an exact subject/version satisfies a named qualification profile for a declared use. It references verification/evidence and records the deciding authority. Qualification does not itself activate a runtime.

A Release is the controlled authorization of a qualified version for a target environment or purpose. It references specification/artifact versions, qualification, approvals, rollout/activation intent and rollback/compensation plan. The system that performs deployment or activation reports the operational outcome; ALDC records it.

## Agent lifecycle contract

ALDC owns the canonical agent registry/registration record, engineering record and lifecycle state. NAF owns the meta-model, schemas, technical identity mechanism and runtime bindings/configuration. An ALDC agent record must reference the NAF technical identity and the exact NAF schema version used to validate its specification.

The agent-specific values determined by ALDC may include mission, responsibilities, expected capabilities, behavioral requirements, autonomy limits, input/output contracts, required tools/integrations, context/memory requirements, dependencies, evaluation criteria and acceptance thresholds.

The ALDC agent lifecycle uses specialized stages documented by the existing A0–A8 specification: intake, design, capabilities/context, prompts/skills, evaluation, build/integration, release, post-deploy operation when enabled, and change/retirement. Stages and evidence may be tailored by a lifecycle profile; they are not a mandatory linear sequence for every agent.

Lifecycle states include proposed, designed, specified, implemented, qualified, release_ready, active, suspended, retiring, retired and rejected. A material behavior change creates a new specification/version and requires re-evaluation of affected evidence. NAF runtime status remains separate.

## Deep Agents harness adapter contract

The adapter must accept an authorized execution request containing WorkUnit references, scope revision, context references, autonomy profile, allowed tools, limits, correlation and idempotency identifiers. It returns a harness run reference and normalized events/results.

The adapter must support start, inspect, cancel/request interruption, collect outputs, collect trace/evidence references and reconcile uncertain outcomes. It must report capabilities and limitations explicitly. Internal subagent, message and memory structures of Deep Agents do not become ALDC domain entities.

### Engineering Agent target and provider binding

The Engineering Agent is invoked only through an authorized EngineeringExecution over accepted WorkUnits. The adapter request is a transport projection of the existing Change, exact ScopeRevision, WorkUnit, authority and context references; it is not a new canonical Assignment entity.

Every repository/workspace mounted for an execution must resolve to an explicit target in the current accepted scope. The target binding identifies the repository/resource and starting revision; the applicable WorkUnit and target-specific authorization determine permitted paths and operations. This applies equally to ALDC's own repository and to external Napse/product repositories. The harness must not infer access from prompt text, organization membership or another target's permission. Multi-target Changes do not imply equal grants across targets.

The execution request may carry an opaque model/runtime configuration reference and requested limits. Provider selection and secret resolution happen outside the domain core. The adapter returns normalized run facts, artifacts, evidence references, limitations and provider/model usage references when available. Raw credentials and provider secrets are never part of the request or report. Model-provider calls are data-egress effects and must pass the applicable NAF/effect authorization boundary; unsupported capabilities and uncertain outcomes are explicit failures or INDETERMINATE results, not silently downgraded behavior.

## Policy, security and reliability

Policy evaluation distinguishes organizational requirements (Napse), project/lifecycle requirements (ALDC) and runtime enforcement (NAF/harness/adapters/effectful tools). ALDC may define a required restriction; only the component executing the protected operation can enforce the denial.

Every command identifies principal, delegated authority, subject, scope and policy context. High-risk operations may require segregation between proposer, executor, verifier and approver. Secrets are referenced, not embedded in specifications, context snapshots or audit payloads.

Distributed operations define timeout, retry, idempotency, cancellation and reconciliation behavior. Cancellation does not imply rollback of already completed external side effects. Revocation or suspension decision and actual operational interruption are recorded separately until confirmed.


## NAF agent-foundation integration adapter — CHG-0002

The NAF adapter is an ALDC infrastructure client for the published NAF HTTP contract. It is injected at the application/integration boundary; the ALDC domain core must not import the NAF SDK, HTTP transport or provider-specific token implementation.

The adapter provides these logical operations:

| ALDC integration operation | NAF contract path | Result owned by |
|---|---|---|
| Provision technical identity | POST /v1/agents | NAF AgentIdentity; ALDC stores its reference |
| Read technical identity | GET /v1/agents/{agent_id} | NAF |
| Validate a product-defined engineering specification revision | POST /v1/agents/{agent_id}/specifications/validate | Product defines semantic content; ALDC submits/reviews the immutable engineering revision; NAF validates the schema |
| Register an implementation/runtime binding | POST /v1/agents/{agent_id}/runtime-bindings | NAF RuntimeBinding |
| Request technical evaluation | POST /v1/agents/{agent_id}/evaluations | NAF EvaluationRun and evidence references |

Every request obtains a fresh access token for the configured NAF audience through an injected service token provider. The adapter does not cache bearer tokens or persist token/secret material. It uses HTTPS, a bounded timeout and response size, no redirects, and a correlation reference on every request. Effectful POSTs require an idempotency key. A timeout, transport failure, redirect or server error after a mutating POST is indeterminate; the adapter does not automatically retry and returns the original idempotency/correlation references so the caller can reconcile without changing the operation identity.

NAF 4xx validation responses remain technical validation/failure results; they do not mutate ALDC lifecycle. NAF identity, valid schema, registered runtime binding and completed technical evaluation are not qualification, approval or release. ALDC remains authoritative for those decisions.

The adapter sends requested_by only as attribution metadata. NAF must derive authenticated actor/tenant/roles from the bearer principal, never from a request-body attribution field. No ALDC Change/Release approval is converted automatically into NAF PolicyAuthority.ALDC effect grants. Runtime grants require a separate exact-scope delegation contract carrying tenant, principal, agent/specification version, runtime binding, capability, operation, target and effect kind.

**Deployment limitation:** this adapter consumes the published NAF OpenAPI contract. The current NAF repository still contains a logical contract projection rather than a deployed HTTP composition root. The adapter can be contract-tested now, but a real ALDC → NAF network connection is not established until NAF handlers, authentication composition and a staging endpoint are deployed and exercised.


## Typed targets and execution grants (initial Core slice)

The executable Core now exposes `TargetRef`, `TargetKind`, `AuthorizationGrant` and
`authorize_work_unit_target` as a pure domain validation boundary.

- A `TargetRef` identifies a logical destination by opaque ID, kind, provider and locator.
  Adapter resolution and remote credential handling remain outside the Core.
- Each externally executed WorkUnit must name a target included in the current
  `ScopeRevision.targets`.
- An `AuthorizationGrant` binds one principal, Change, exact ScopeRevision, target,
  allowed action set and validity interval.
- The pure authorization check rejects stale scope grants, target/principal/action
  mismatches, unbound WorkUnits and expired grants before an external adapter acts.

This slice validates a grant supplied by the application; it does not yet persist or
issue grants, resolve repository locators, authenticate principals, revoke grants,
or enforce permissions in a process sandbox. Those remain required application,
policy and adapter work before the Engineering Agent can safely execute repository
effects. It is not a production authorization system by itself.
