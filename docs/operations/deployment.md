# ALDC — Deployment and operations

**Status:** draft  
**Version:** 0.1.0

## Deployment scope

ALDC deployment consists of the control core, lifecycle/workflow execution, policy and authorization capabilities, evidence/audit storage, integration adapters and user/agent interfaces. The exact service split is not prescribed.

A modular monolith is acceptable initially. Extract independent services only when availability, isolation, scaling, ownership or integration constraints justify the operational cost.

## Engineering harness

Deep Agents is the selected harness for ALDC engineering agents. Its execution environment must be isolated according to the autonomy profile and risk of each WorkUnit. Filesystem, terminal, network, secrets and tool permissions must be explicit and enforced outside model instructions.

LangGraph provides ALDC workflow/runtime orchestration. LangChain components may provide model and tool integrations. LangSmith is optional; it is not a source of lifecycle authority or the sole audit record.

## External dependencies

ALDC may integrate with:
- NAF for agent schemas, identity, registration, configuration, evaluation execution and agent operations;
- source-control and code-review providers;
- CI/build/test systems;
- artifact and package registries;
- deployment and infrastructure platforms;
- identity providers and secrets managers;
- observability and incident systems.

Every integration declares operations, capabilities, required permissions, timeouts, idempotency, event delivery behavior and reconciliation strategy.

## Environments and release

Use separate development, validation/staging and production environments when justified by risk. Production credentials must not be available to untrusted pull-request jobs or unrestricted engineering agents.

A release record identifies its subject/version, evidence set, approvals, target environment, rollout plan, rollback/compensation strategy and responsible authority. The deployment provider reports the actual outcome; ALDC records it.

## Persistence, events and backup

Selected storage must preserve authoritative lifecycle records and revision history, approvals, policy decisions, audit events, evidence descriptors and immutable references, idempotency/correlation data, and workflow recovery/reconciliation state.

Backups must be encrypted, access-controlled and periodically restore-tested. Event consumers must tolerate duplicate and out-of-order delivery. Retention follows applicable Napse or consumer policy.

## Security operations

Use least-privilege service identities, short-lived credentials where available, secret references instead of secret values, network egress controls and audit logging. The harness cannot inherit broad production permissions by default.

Suspension/revocation paths must remain available during partial outage. If a connected executor is unavailable, ALDC records the action as requested or indeterminate rather than falsely reporting completion.

## Observability and incidents

Monitor control-plane availability, workflow queue/latency, adapter failures, event lag, rejected authorization, verification failures and reconciliation backlog. Logs and traces carry correlation identifiers and redact secrets or sensitive content.

An incident process preserves evidence, contains affected execution, revokes or suspends authority when required, reconciles external state and records follow-up changes.

## Deployment status

This document describes operational requirements, not a deployment topology already implemented. Cloud provider, database, queue, workflow persistence engine and specific observability products remain implementation decisions.
