# ALDC project state

**Snapshot:** 2026-12-17, America/Sao_Paulo  
**Repository:** Napse-Digital/ALDC  
**Current maturity:** documented engineering/lifecycle library and validation tooling; executable domain core not yet implemented.

## 1. Product and domain

ALDC (Agent Lifecycle Development & Control) is an integrated engineering lifecycle and control system for software and agents. It is intended to be modular and reusable across projects without imposing their language, framework, model provider, CI/CD or infrastructure.

SLDC is the software-engineering domain inside ALDC. The agent lifecycle domain handles agent specification, capabilities, autonomy, evaluation, qualification, release and controlled evolution. Both share a core for Projects, Changes, WorkUnits, executions, artifacts, evidence, verification, approvals, policy and release.

Change is the central governance unit. A single Change may coordinate work across multiple repositories and targets when they form one coherent outcome. Specialized domains contribute their own gates and evidence without creating a second control plane.

## 2. What exists today

The repository contains:
- root agent instructions, glossary and domain guidance;
- product, architecture, workflow, operating-model and security documentation;
- ADRs for library/runtime separation, integrated ALDC product direction, NAF authority, Deep Agents harness, and SLDC/agent engineering domains;
- a conceptual Change data model and an OpenAPI draft;
- versioned skills, prompts, templates, engineering standards and proposed Napse governance contracts;
- bootstrap tooling in scripts/aldc.py;
- library validator in scripts/validate_library.py;
- tests for bootstrap and library validation;
- GitHub Actions workflow for library validation.

These assets establish a reusable engineering method and a documented target architecture. Their existence does not establish that the corresponding runtime behavior is implemented or enforced.

## 3. What is not implemented

At this snapshot, ALDC does not yet provide an executable domain/control core for:
- canonical Project and Change records;
- ScopeRevision and WorkUnit persistence/lifecycle;
- EngineeringExecution and artifact references;
- Evidence, Verification, Approval and AuthorityDecision services;
- valid state transitions and policy enforcement;
- durable orchestration, pause/resume and recovery;
- the Deep Agents harness adapter connected to authorized ALDC operations;
- a working ALDC API/service/CLI for lifecycle operations.

The src/ directory is still an implementation placeholder. The data model, API and lifecycle documents are specifications, not proof of a running system. The current issue tracker remains unconfigured.

## 4. Architecture decisions currently established

- **ALDC is one integrated lifecycle system.** SLDC and agent lifecycle are specialized engineering domains over a shared core.
- **Change is the governance unit.** It can coordinate software, agent, infrastructure and policy changes across repositories.
- **Deep Agents is the ALDC engineering harness.** LangGraph is the selected orchestration/runtime layer; LangChain abstractions may be used; LangSmith is optional.
- **NAF is separate.** NAF owns the agent meta-model/schema, technical identity mechanism and RuntimeBinding. ALDC owns agent-specific specification values, canonical agent registry/registration records, engineering lifecycle and qualification/release decisions.
- **NAF is not required to build ALDC.** ALDC must be able to govern its own development and the initial NAF implementation before NAF has a working runtime.
- **Chavess is excluded from the current baseline.** It is not an obligatory tool, harness or upstream system.
- **Napse Digital Desktop is a separate consumer.** It must not become a duplicate lifecycle or runtime authority.

The detailed records are in docs/architecture/decisions/ and docs/repository-architecture.md. Treat status labels and approval scope exactly as recorded; accepted-as-direction is not proof of implementation.

## 5. NAF project relationship

The target NAF repository is https://github.com/Napse-Digital/napse-agent-framework. It currently contains a draft v0.1.0 product/architecture/contract baseline and no executable runtime or SDK.

The legacy NAF SDK repository is https://github.com/Napse-Digital/Naf-Sdk. It is a reference implementation to inspect selectively, not the destination architecture. The repository-level inventory is maintained in the NAF destination at docs/migration/legacy-reconstruction-map.md. It maps reusable and adaptable code, work that belongs in ALDC, legacy decisions to supersede, and implementation gaps.

The main legacy lesson is that the old NAF package mixed agent runtime concerns with coding-agent engineering orchestration, static control-plane catalogs, a mocked frontend and placeholder integrations. Do not recreate Napse Core/Chavess as a parallel engineering governance layer inside NAF.

## 6. Where the project stopped

The project stopped after the documentary/architectural consolidation and before the first executable ALDC core implementation.

The boundary is deliberate:
- the shared engineering domain and Change-centered model have been described;
- the NAF/ALDC authority boundary is now explicit;
- the engineering harness selection is recorded;
- the old NAF SDK has been mapped for selective migration;
- the initial implementation sequence is defined;
- no runtime code has been written for the ALDC domain core in this phase.

The next implementation phase starts inside ALDC, not NAF: make the smallest independently testable lifecycle domain executable, then use it to govern further work on ALDC and NAF.

## 7. Next phase — minimum executable ALDC core

The current planning baseline includes:
- Project;
- Change;
- ScopeRevision;
- WorkUnit;
- EngineeringExecution;
- ArtifactReference;
- Evidence;
- Verification;
- Approval and authority decisions;
- policy/authority checks and valid lifecycle transitions;
- a Deep Agents harness adapter that invokes only authorized ALDC operations.

The first implementation must not depend on a running NAF instance and must not assume a persistence technology, service topology or broad UI before the domain contracts prove the need. Acceptance requires tests for valid/invalid transitions, scope changes, evidence provenance, approval authority, blocked/waived gates and retry/recovery semantics where applicable.



## NAF agent-foundation adapter — CHG-0002

ALDC PR #11 (merge commit a4a31623d8367a607f1df9454bfa39ad80044b8c) adds an outbound HTTP adapter against the published NAF OpenAPI projection. PR #11 contains technical identity create/read, specification validation, runtime-binding registration and technical evaluation requests. Each call requests a fresh service token for the NAF audience; mutating POSTs carry idempotency and correlation identifiers. The adapter validates response resources and returns indeterminate for ambiguous mutating outcomes rather than retrying.

ALDC remains canonical registry/lifecycle authority; NAF owns technical identity/schema/runtime binding/evaluation. NAF technical evaluation is evidence, not qualification/release. The adapter does not translate ALDC lifecycle approvals into runtime grants. It is infrastructure code outside aldc/core.

PR CI [50216794298](https://github.com/Napse-Digital/ALDC/actions/runs/50216794298) and post-merge main CI [50217069713](https://github.com/Napse-Digital/ALDC/actions/runs/50217069713) passed 52 tests and repository validation. PR #11: https://github.com/Napse-Digital/ALDC/pull/11.

**Limit:** NAF currently provides an OpenAPI contract projection but no deployed HTTP composition root. This is a tested outbound client, not a live end-to-end network connection. Deployment credentials, issuer/claim mapping and staging integration remain external prerequisites. P1 human maintainer acceptance remains pending; this adapter does not unblock P2 on its own.
