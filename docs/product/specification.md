# ALDC — Product Specification

**Version:** 0.1.0  
**Status:** draft  
**Scope:** engineering lifecycle control for software and agent systems.

## Purpose

ALDC is an integrated engineering lifecycle and control system. It organizes and governs engineering work, changes, work units, executions, artifacts, evidence, verifications, approvals, qualifications and releases.

Engineering work is conducted primarily by agents. ALDC provides the domain model, workflows, policies, authorization, verification and audit controls that bound their work. Agents may plan, delegate, implement, inspect and correct work, but cannot grant themselves authority or alter authoritative lifecycle state without an authorized ALDC operation.

## Product model

ALDC contains two specialized engineering domains over a shared control core:

- **SLDC — Software Lifecycle Development & Control:** governs engineering of software, services, APIs, libraries, infrastructure definitions, runtimes and integrations. Agents conduct the work using the applicable engineering workflow and tools.
- **Agent lifecycle engineering:** governs engineering of agents and agent systems. It preserves agent-specific concerns such as identity references, mission, capabilities, behavior, autonomy, tools, context, memory, model/runtime dependencies, evaluation and activation.

These are domains within one integrated ALDC system, not necessarily separate products or control planes. Shared lifecycle primitives do not erase domain-specific phases, evidence or acceptance criteria.

## Primary capabilities

1. Project and target management.
2. Change intake, scope, planning and lifecycle control.
3. Work-unit decomposition, assignment and execution coordination.
4. Agent-led engineering orchestration.
5. Harness integration, with Deep Agents selected for ALDC engineering agents.
6. Verification, evidence collection and qualification.
7. Policy evaluation, approval, release authorization and revocation.
8. Integration with NAF, source-control systems, CI/CD, artifact systems and operational platforms.
9. Audit trail, event correlation and recovery from indeterminate distributed operations.

## Authority and ownership

| Concern | Authority |
|---|---|
| Project, Change, WorkUnit and engineering execution records | ALDC |
| Product-semantic mission and agent requirements | Consuming product and responsible owners |
| Immutable engineering specification revision, engineering criteria, qualification and release | ALDC |
| Agent specification meta-model, schemas and technical identity mechanisms | NAF |
| Product domain data, tenants, membership, permissions and business-effect authorization | Consuming product |
| Agent technical identity mechanism | NAF |
| Canonical agent registry and engineering/lifecycle record | ALDC |
| Runtime binding and runtime configuration | NAF |
| Agent lifecycle record, lifecycle state, qualification and release decision | ALDC |
| Runtime configuration, bindings and execution state | NAF or selected external runtime |
| Organization-wide security, privacy and autonomy requirements | Napse |
| Technical enforcement of policy outcomes | NAF, harness, adapters and effectful systems; the product remains the permission authority |

The consuming product and its responsible owners determine the semantic content of an agent's specification: mission, responsibilities, product data boundaries, expected behavior and domain effects. ALDC records and versions the immutable engineering revision, applies engineering criteria and owns qualification/release and the canonical agent lifecycle record. NAF defines and validates the technical schema, provides the technical identity mechanism and materializes runtime bindings/configuration; it must not become a competing canonical registry or a source of product permissions. A release authorizes a version for use, not an individual business effect.

## Engineering orchestration

Deep Agents is the selected harness for agents conducting engineering work inside ALDC. The ALDC orchestrator uses the LangChain ecosystem: Deep Agents as harness, LangGraph as workflow/runtime orchestration, and LangChain abstractions where useful. LangSmith is optional for observability and evaluation.

This stack is internal to ALDC. It is not imposed on software or agents managed by ALDC. Managed projects can use different languages, frameworks, model providers, runtimes and deployment systems through compatible adapters.

Chavess is not a required component or architectural dependency in this baseline.

## Out of scope

ALDC is not:
- a general-purpose agent runtime or replacement for NAF;
- a universal production monitoring platform;
- a mandatory CI/CD provider, source-control system or artifact store;
- a requirement that managed projects use Deep Agents, LangGraph or LangChain;
- an authority that can assert operational success without evidence from the system that performed the operation.

## Lifecycle and control principles

- Every controlled operation has an identified principal, scope and authorization.
- Changes and scope revisions remain traceable.
- Work units and executions are independently identifiable.
- Evidence is linked to the exact subject and version it supports.
- Verification outcomes are distinct from approval decisions.
- Qualification is distinct from runtime activation.
- Release authorization does not prove deployment or availability.
- Cancellation, suspension, revocation and rollback are distinct actions.
- Indeterminate external results are reconciled, never guessed.
- Human approval is required wherever the applicable risk profile or policy demands it.

## Product status

This document describes target behavior and contractual responsibilities. It does not claim that every module, policy engine, adapter, workflow, API or enforcement mechanism is implemented. Each capability becomes implemented only when its behavior is validated by tests and operational evidence.
