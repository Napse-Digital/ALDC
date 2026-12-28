# ALDC project state

**Snapshot:** 2026-12-18, America/Sao_Paulo  
**Repository:** Napse-Digital/ALDC  
**Current maturity:** documented engineering/lifecycle library plus a merged, dependency-free in-memory executable domain core; persistence, service/API hosting, trusted identity enforcement and full runtime governance remain future work.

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
- pure, dependency-free in-memory executable lifecycle core under `aldc/core/` (P1; merged in PR #10);
- bootstrap tooling in scripts/aldc.py;
- library validator in scripts/validate_library.py;
- tests for bootstrap and library validation;
- GitHub Actions workflow for library validation.

These assets establish a reusable engineering method and a documented target architecture. Their existence does not establish that the corresponding runtime behavior is implemented or enforced.

## 3. What is not implemented

At this snapshot, ALDC does not yet provide an executable domain/control core for:
- durable canonical Project and Change records;
- ScopeRevision and WorkUnit persistence;
- persistent EngineeringExecution and artifact references;
- durable Evidence, Verification, Approval and AuthorityDecision services;
- authenticated authority provisioning and external policy enforcement;
- durable orchestration, pause/resume and recovery;
- the Deep Agents harness adapter connected to authorized ALDC operations;
- a working ALDC API/service/CLI for lifecycle operations.

The `aldc/core/` package now implements pure in-memory domain records and commands; the data model, API and lifecycle documents remain broader specifications, not proof of a running service. The current issue tracker remains unconfigured.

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

The target NAF repository is https://github.com/Napse-Digital/napse-agent-framework. It currently contains a draft v0.1.0 product/architecture/contract baseline, reference identity/authorization/dispatch components and an in-process FastAPI composition. It has no deployed service or public SDK.

The legacy NAF SDK repository is https://github.com/Napse-Digital/Naf-Sdk. It is a reference implementation to inspect selectively, not the destination architecture. The repository-level inventory is maintained in the NAF destination at docs/migration/legacy-reconstruction-map.md. It maps reusable and adaptable code, work that belongs in ALDC, legacy decisions to supersede, and implementation gaps.

The main legacy lesson is that the old NAF package mixed agent runtime concerns with coding-agent engineering orchestration, static control-plane catalogs, a mocked frontend and placeholder integrations. Do not recreate Napse Core/Chavess as a parallel engineering governance layer inside NAF.

## 6. Current implementation checkpoint

The documentary baseline has advanced into a first executable slice:
- the shared engineering domain and Change-centered model are documented;
- the NAF/ALDC authority boundary is explicit;
- the ALDC engineering core exists under `aldc/core/` and is merged;
- NAF P2–P5 contract/reference increments have been merged in the NAF repository;
- ALDC's outbound NAF adapter is merged, but it currently targets the OpenAPI projection rather than a deployed HTTP service.

The ALDC core remains pure and in-memory. The wider initiative is currently in NAF P5. The NAF HTTP composition root now exists as an in-process reference app; live ALDC→NAF staging connectivity still requires a deployed service and deployment-owned identity configuration.

## 7. P1 — minimum executable ALDC core (merged)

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

The first implementation remains independent of a running NAF instance and deliberately does not select a persistence technology, service topology or broad UI. P1 is integrated in [PR #10](https://github.com/Napse-Digital/ALDC/pull/10), merge commit `1cc593b338ba849f789bf2b98feb99d59ca9471b`; final CI [50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) passed 39 tests. Its acceptance scope is the in-memory lifecycle domain only; persistence, trusted identity and external policy enforcement are not included.



## NAF agent-foundation adapter — CHG-0002

ALDC PR #11 (merge commit a4a31623d8367a607f1df9454bfa39ad80044b8c) adds an outbound HTTP adapter against the published NAF OpenAPI projection. PR #11 contains technical identity create/read, specification validation, runtime-binding registration and technical evaluation requests. Each call requests a fresh service token for the NAF audience; mutating POSTs carry idempotency and correlation identifiers. The adapter validates response resources and returns indeterminate for ambiguous mutating outcomes rather than retrying.

ALDC remains canonical registry/lifecycle authority; NAF owns technical identity/schema/runtime binding/evaluation. NAF technical evaluation is evidence, not qualification/release. The adapter does not translate ALDC lifecycle approvals into runtime grants. It is infrastructure code outside aldc/core.

PR CI [50216794298](https://github.com/Napse-Digital/ALDC/actions/runs/50216794298) and post-merge main CI [50217069713](https://github.com/Napse-Digital/ALDC/actions/runs/50217069713) passed 52 tests and repository validation. PR #11: https://github.com/Napse-Digital/ALDC/pull/11.

**Limit:** NAF now provides an in-process reference FastAPI composition root, but no deployed HTTP service or staging endpoint. The ALDC adapter remains a tested outbound client; live network connectivity, deployment credentials, issuer/claim mapping and staging integration remain external prerequisites.


## 8. Evidence — ALDC P1 and NAF adapter

- P1 core: [ALDC PR #10](https://github.com/Napse-Digital/ALDC/pull/10), merge commit `1cc593b338ba849f789bf2b98feb99d59ca9471b`; 39-test CI [50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336).
- NAF outbound adapter: [ALDC PR #11](https://github.com/Napse-Digital/ALDC/pull/11), merge commit `a4a31623d8367a607f1df9454bfa39ad80044b8c`; 52-test PR and post-merge CI.
- The adapter test passed against the NAF in-process FastAPI/ASGI composition in workflow [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975). This is not proof of live ALDC→NAF network connectivity; a deployed service, staging IdP/service credentials and staging conformance remain pending.


## NAF integration runner reconciliation — 2026-12-18

- NAF FastAPI reference composition is merged in NAF PR #13; current NAF `main` baseline is `e48fd988e6d3d4fe48ae2146657d47775acb0cf5`.
- ALDC PR #14 (documentation reconciliation) merged as `76999aa440e5d3677c686bf885aa069a8fd181d9`; PR #15 (manual combined-checkout runner) merged as `6fe9a0dbc0a621c5028fef13fd3f914b17d53272`.
- The manual workflow checks out private NAF using `NAF_REPOSITORY_READ_TOKEN`, with checkout credential persistence disabled. Combined run [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975) completed successfully; the secret-presence check and private checkout passed.
- The actual adapter test `test_actual_aldc_adapter_drives_every_naf_operation_over_asgi_http` ran without skip: **1 test, OK**. This validates the actual ALDC adapter against the NAF in-process FastAPI/ASGI composition.
- OPS-0002 is complete for the in-process runner and its successful combined test. The workflow result confirms that the secret grants usable repository read access; the token's exact configured permission scope is not exposed in workflow logs.
- CHG-0010's in-process integration acceptance is complete. P5/CHG-0009 production acceptance remains open for the separate IdP, secret-manager, distributed-storage, external-audit, deployment, real-adapter and operational-security gates. No production service or staging connectivity is claimed.

## Agent version lifecycle and transition control — CHG-0003 (2026-12-18)

- ALDC PR #17 is merged to `main`; it introduced project-scoped agent registration and Git-backed immutable version references. ALDC `main` baseline: `425d75686ad2f509fd375f2d0aae03691ef8146a`.
- Current lifecycle work is ALDC Draft PR #18, branch `feat/agent-version-transition-control`, head `e3ffbdf6530410639f5b50110cfd989040001800`: https://github.com/Napse-Digital/ALDC/pull/18.
- NAF matching contract work is Draft PR #16, branch `feat/version-transition-execution-control`, head `6dad7c59352351f48a6dadcfee71388aa0b5d239`: https://github.com/Napse-Digital/napse-agent-framework/pull/16.
- ALDC domain rules: one active version; transition blocks new execution admission; quiescence must be proven before human approval; activation changes the version pointer only after approval; rollback selects only unresumed checkpoints for the exact restored semantic version and immutable Git ref.
- ALDC validates NAF response data through `aldc/adapters/naf_execution_control.py`, using the trusted expected agent, tenant, semantic version, immutable Git ref and transition. The integration contract test serializes actual NAF receipt objects and maps them into ALDC objects.
- Latest ALDC CI [50358939084](https://github.com/Napse-Digital/ALDC/actions/runs/50358939084): **91 tests passed**, 3 skipped in the standalone workflow (NAF not installed). NAF CI [50358291499](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50358291499): **237 tests passed** and OpenAPI syntax validation passed.
- The ALDC manual integration workflow now runs both NAF's existing ASGI adapter integration and the new cross-repository receipt serialization/mapping test. It still needs a manual dispatch with NAF ref `feat/version-transition-execution-control`.
- NAF currently provides typed contracts, serializers, ports and trusted invocation-ledger reconciliation only. There is no generic execution worker, interruption/resume HTTP endpoint or durable checkpoint backend; production interruption/resumption is not implemented or claimed.
- No PR #18 or #16 merge, production deployment or release has occurred. Human review remains required.


## CHG-0003 / NAF reconciliation — 2026-12-18

NAF SQLite checkpoint metadata repository merged through PR #20 (`b2d6255223cc7de3ffbbe1ef878ae3e052317dbb`); original divergent PR #17 closed as superseded. NAF PR CI `50387856991` and post-merge main CI `50387962756` passed 259 tests and OpenAPI validation. ALDC standalone CI `50388209578` passed 91 tests with 3 cross-repository tests skipped. The updated manual combined workflow against NAF `main` remains unexecuted; no runtime adapter or snapshot-byte store is available yet.


## Reconciliation — current version-transition state (2026-12-18)

The earlier checkpoint text in this file that labels ALDC PR #18 or NAF PR #16 as Draft is historical and superseded. Current GitHub state:

- ALDC PR #18 is merged to `main` as `a6072754d53bb9bd716f826b25a86a0e0548a5c4`.
- NAF PR #16 (framework-neutral transition contracts), #18 (adapter conformance criteria), #19 (typed capability declaration/fail-closed preflight) and #20 (SQLite checkpoint metadata repository) are merged. NAF PR #17 was closed as superseded, not merged.
- NAF post-PR20 main CI [50387962756](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50387962756) and subsequent documentation CI [50388102736](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50388102736) passed 259 tests and OpenAPI YAML validation.
- ALDC main CI [50388209578](https://github.com/Napse-Digital/ALDC/actions/runs/50388209578) passed 91 tests; 3 cross-repository tests were expected skips in isolated CI.
- The updated manual combined workflow including transition receipt-contract integration has not yet been run against NAF `main`. The earlier successful run [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975) proves the older CHG-0010 ASGI integration only.
- NAF SQLite storage is metadata-only; it does not persist runtime snapshot bytes. No concrete runtime adapter/worker has demonstrated actual interruption, snapshot durability, effect reconciliation and exact-version restoration.
- No runtime target is selected. Keep NAF framework-neutral; do not infer LangGraph/Deep Agents as a universal runtime.

A live repository check on 2026-12-18 found no open PRs or issues in either ALDC or NAF.
