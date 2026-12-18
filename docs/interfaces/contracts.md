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

- NAF defines the agent meta-model, identity mechanism, schema and structural validation.
- ALDC determines the agent-specific specification values and requirements, stores the approved engineering version, and governs its lifecycle.

ALDC stores a reference to the NAF-issued technical identity. It owns the lifecycle record, lifecycle state, evidence, qualification, approvals and release decisions. NAF owns runtime registration, configuration, execution/session state and operational health. Do not merge lifecycle state with runtime state.

The agent-specific specification may include mission, responsibilities, expected capabilities, behavior, autonomy limits, input/output contracts, required tools/integrations and evaluation/acceptance criteria. ALDC determines these values through engineering. NAF defines the schema and validates compatibility.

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
- create or update an engineering record referencing a NAF agent identity;
- submit specification values for NAF schema validation;
- request NAF-side evaluation;
- record NAF operational events;
- qualify an agent version;
- authorize activation, suspension, reactivation or retirement;
- reconcile lifecycle state with runtime state.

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
