# ALDC session checkpoint

**Updated:** 2026-12-18 (America/Sao_Paulo)  
**Initiative:** NAPSE Foundation Reconstruction  
**Repository:** https://github.com/Napse-Digital/ALDC  
**Working branch:** feat/agent-version-transition-control (ALDC PR #18, Draft)  
**Current ALDC status:** P1 core and P2 NAF adapter integrated; CHG-0003 version transition implementation in progress; P2 identity/specification contract and outbound adapter delivered; actual adapter-to-NAF FastAPI/ASGI integration passed in-process; deployed HTTP service and staging connectivity remain pending.  
**Joint initiative phase:** NAF P5 — runtime authorization and effect-boundary completion  
**Status:** P1 core merged to main via PR #10; P1 implementation is integrated. Joint initiative currently advances through NAF P5; actual ALDC adapter-to-NAF in-process integration passed in workflow [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975); deployed service, staging and production security acceptance remain open.  
**Active Change:** local CHG-0003 version transition control; CHG-0001 and CHG-0002 are merged

## Baseline

P0 and P1 are integrated into `main`; the joint Napse Foundation initiative is currently working through NAF P5. Phase 0 was merged into main. The issue tracker remains unconfigured. CHG-0001 is the bootstrap Change record for this first executable slice; it is stored as Markdown because the ALDC runtime cannot yet persist formal Change records.

## P1 result

A pure, dependency-free domain core now exists under aldc/core/. It models Project, Actor, Change, ScopeRevision, WorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification, RoleAssignment, AuthorityDecision and Approval. Pure commands implement scope revision, work decomposition, execution/retry, evidence, verification, authority decisions and evidence-backed completion.

The core remains in-memory. It is not an ALDC service, database, API, policy engine, remote orchestrator or production authorization boundary.

## Test-first evidence

- Tests-only commit before the first implementation: 231b3359ad78d0b98af5179f2e68814563e3943b.
- Initial RED (expected missing-module failure): https://github.com/Napse-Digital/ALDC/actions/runs/50196434582.
- Additional scope/authority tests were committed separately before their corrections; RED runs: https://github.com/Napse-Digital/ALDC/actions/runs/50197148496 and https://github.com/Napse-Digital/ALDC/actions/runs/50197436644.
- GREEN after the domain corrections: https://github.com/Napse-Digital/ALDC/actions/runs/50197515771.
- Final test-only assertions: commit e36d70baee60846429ea0eef3c6c5e3c694d13cc.
- Final GREEN: https://github.com/Napse-Digital/ALDC/actions/runs/50197622336 — repository validator PASS, 39 tests PASS.

## Review

- Specification review: pass for CHG-0001's bounded scope.
- Engineering standards review: pass; stdlib-only, pure commands and immutable records, no infrastructure/runtime additions.
- Security review: bounded pass with residual risks clearly recorded; no authentication, trusted role provisioning, durable/tamper-resistant audit store, concurrency control or policy enforcement is implemented.

## Current handoff

- Work item: [P1 core](../../.napse/tasks/p1-executable-core.md)
- Architecture decision: [ADR-0006](../../docs/architecture/decisions/ADR-0006-initial-executable-domain-core.md)
- Change record: [CHG-0001](changes/CHG-0001-aldc-executable-core-p1.md)
- PR #10: https://github.com/Napse-Digital/ALDC/pull/10 (merged 2026-12-18).
- Merge commit: `1cc593b338ba849f789bf2b98feb99d59ca9471b`.
- Final implementation CI: [run 50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) — repository validator and all 39 tests passed.
- The core is integrated into `main`; its documented boundary remains an in-memory domain package, not a persistent ALDC service/API.


## CHG-0002 — NAF agent-foundation adapter

- PR: https://github.com/Napse-Digital/ALDC/pull/11 (merged)
- Merge commit: a4a31623d8367a607f1df9454bfa39ad80044b8c
- Tests-first RED: [50215160658](https://github.com/Napse-Digital/ALDC/actions/runs/50215160658) failed on the absent adapter module; existing 40 tests passed.
- PR CI: [50216794298](https://github.com/Napse-Digital/ALDC/actions/runs/50216794298) passed 52 tests.
- Post-merge main CI: [50217069713](https://github.com/Napse-Digital/ALDC/actions/runs/50217069713) passed 52 tests and repository validation.
- Provides NAF AgentIdentity create/read, specification validation, RuntimeBinding registration and EvaluationRun request through an injected outbound transport and audience-specific token provider.
- No token cache; HTTPS-only; response validation; correlation/idempotency headers; no automatic retry of ambiguous mutating POSTs.
- ADR-0007 and the interface/architecture contracts record the authority boundary.
- NAF has no deployed HTTP composition root yet. The outbound adapter is implemented against its OpenAPI projection; live staging connectivity remains unverified. Feature branch was automatically removed after merge.
- P1 was subsequently integrated by PR #10; P1 is no longer a blocker. P2 contract work exists in NAF and the outbound adapter is merged, but actual staging connectivity still depends on a deployed NAF HTTP composition root.


## P1 reconciliation — CHG-0001 merged

The prior checkpoint incorrectly retained the pre-merge state. GitHub confirms ALDC PR #10 merged on 2026-12-18 as `1cc593b338ba849f789bf2b98feb99d59ca9471b`. The tests-first implementation and final 39-test CI are recorded above. The executable core remains deliberately in-memory and does not provide persistence, API/service hosting, authentication, policy enforcement or deployment. This is a documentation status correction; no production capability is inferred from the merge.


## Continuity checkpoint — shared initiative

- ALDC P1 is done (PR #10); P2 identity/specification integration adapter is done (PR #11).
- NAF P2 and P4 contract/reference slices are merged; NAF P5 is the active joint phase.
- The P3 runtime integration path remains partial: ALDC's HTTP client is tested against the NAF OpenAPI projection, but no deployed NAF HTTP composition root/staging endpoint exists.
- The roadmap table is the sequencing guide across both repositories. NAF's roadmap and task register hold the current P5 implementation queue.
- On the owner's message "próximo", resume the next ready, dependency-unblocked task. Ask only for unresolved architecture/language/framework/provider/security/product-scope decisions; otherwise execute the existing plan and update both caches.


## NAF FastAPI HTTP composition update — 2026-12-18

- NAF accepted FastAPI as its HTTP framework in ADR-0009 and is implementing CHG-0010 in draft [PR #13](https://github.com/Napse-Digital/napse-agent-framework/pull/13).
- The NAF branch currently contains a process-local reference app with routes for the five operations used by ALDC's existing outbound adapter. It verifies signed `tenant_refs` and `roles` claims; each operation's required role is supplied by the NAF application composition.
- NAF reported GREEN CI at 216 tests with OpenAPI validation on implementation commit `6a7a22483a89ca5265b3d9aa36cb73900c9db18b`; later OpenAPI/continuity updates are subject to their own CI.
- ALDC CHG-0002 remains correctly marked done as an outbound client implementation. This does not establish live integration: the NAF PR still lists an actual cross-repository test that drives `NafAgentFoundationAdapter` over HTTP into the FastAPI app as outstanding.
- An optional combined-checkout integration harness has been added at `tests/test_naf_fastapi_integration.py`; it drives the actual ALDC adapter over Starlette TestClient/ASGI into NAF when the NAF package and `[test]` dependencies are installed. The isolated ALDC workflow does not install the separate NAF repository, so the test is expected to skip there. It has not yet been executed in a combined checkout.
- No NAF service is deployed; no production persistence, IdP, service credential integration or staging connectivity is inferred from the draft PR.


## NAF FastAPI composition merge — 2026-12-18

- NAF PR #13 merged into `main` as `dc65c4db8ad7d88d81a574dcee5327f21cd27bf1`.
- NAF post-merge CI [50312094888](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50312094888) passed 216 tests and OpenAPI YAML validation.
- NAF now has an in-process FastAPI reference application for the five operations consumed by ALDC's outbound adapter. It derives tenant and role authority from verified `tenant_refs` and `roles` claims. No production service or staging connectivity is deployed.
- The ALDC test `tests/test_naf_fastapi_integration.py` exercises the actual adapter against NAF through TestClient/ASGI when both repositories are available in one Python environment. The standalone ALDC CI [50307797606](https://github.com/Napse-Digital/ALDC/actions/runs/50307797606) passed 53 tests but skipped this integration test because NAF is not installed in the isolated job.
- Manual combined-checkout invocation from ALDC repository root, with NAF at sibling path `../napse-agent-framework`:
  `python -m pip install -e ../napse-agent-framework[test]`
  `python -m unittest discover -s tests -p 'test_naf_fastapi_integration.py' -v`
- The test has not yet run in a combined checkout. ALDC CHG-0002 remains complete as the outbound-client implementation; the cross-repo HTTP execution criterion remains an open integration follow-up.


## NAF FastAPI composition and guarded integration runner — 2026-12-18

- NAF PR #13 merged into NAF `main` as `dc65c4db8ad7d88d81a574dcee5327f21cd27bf1`; post-merge CI [50312094888](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50312094888) passed 216 tests and OpenAPI validation.
- NAF's FastAPI app is an in-process reference composition for ALDC's five adapter operations. It is not a deployed service and does not imply production persistence or staging connectivity.
- ALDC's actual-adapter integration test is at `tests/test_naf_fastapi_integration.py`. The isolated ALDC workflow skips it because the NAF package is absent from that job.
- ALDC PR #15 merged into `main` as `6fe9a0dbc0a621c5028fef13fd3f914b17d53272`. It adds a manual-only cross-repository workflow, guarded by the dedicated `NAF_REPOSITORY_READ_TOKEN` secret, and static tests for its security/execution contract. The secret must have only `Contents: read` access to the NAF repository; the workflow does not create or reveal it.
- Tests-first evidence: RED [50313325924](https://github.com/Napse-Digital/ALDC/actions/runs/50313325924) (3 new workflow contract tests fail because workflow absent); GREEN [50313430938](https://github.com/Napse-Digital/ALDC/actions/runs/50313430938) and latest branch run [50313603884](https://github.com/Napse-Digital/ALDC/actions/runs/50313603884) passed 56 tests. The actual cross-repo integration test was skipped in the isolated workflow.
- OPS-0002 is recorded in `.napse/tasks/OPS-0002-naf-fastapi-integration-runner.md`. The test runner is merged but has not yet been manually dispatched; the read-only repository secret is a prerequisite.
- Post-merge ALDC validation [50327559389](https://github.com/Napse-Digital/ALDC/actions/runs/50327559389) completed successfully. No production deployment or network connection is claimed.


## NAF integration verification — 2026-12-18

- NAF `main` now includes documentation reconciliation commit `e48fd988e6d3d4fe48ae2146657d47775acb0cf5` (NAF PR #15), recording the successful ALDC adapter integration and updating its README/task register.
- ALDC manual combined workflow [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975) successfully checked out private NAF and ran `test_actual_aldc_adapter_drives_every_naf_operation_over_asgi_http` without skip: **1 test, OK**.
- This verifies all adapter operations against the NAF in-process FastAPI/ASGI composition. It does not establish a deployed NAF service, network/staging connection or production readiness.
- ALDC PR #16 remains open for the human review required by `AGENTS.md`; its branch CI passed before this source-baseline reconciliation and is being rerun after the update.


## CHG-0003 — agent version transition control (2026-12-18)

- Current ALDC `main` baseline remains `425d75686ad2f509fd375f2d0aae03691ef8146a`; current working branch head is `e3ffbdf6530410639f5b50110cfd989040001800`. ALDC Draft PR #18: https://github.com/Napse-Digital/ALDC/pull/18.
- ALDC PR #17 is merged. PR #18 implements project-scoped agent lifecycle transition: interrupting → quiesced → approved → activated. A single current semantic specification version + immutable Git ref is held per project agent. GitHub remains the source of truth; no central NAF artifact store is added.
- Beginning an update or rollback blocks new execution admission without changing the active version pointer. ALDC accepts only a quiescence receipt matching agent, trusted tenant, semantic version, immutable Git ref and transition; it requires admission closed, zero running executions and one full checkpoint descriptor per observed running execution.
- Interruption records preserve the update/rollback cause and exact NAF checkpoint descriptor. Approval and activation are distinct. Rollback emits only unresumed checkpoints whose semantic version and immutable Git ref match the restored version. Resume receipts are bound to checkpoint, execution, agent, tenant, both version identifiers and the activation transition. A further transition is blocked while restored-version checkpoints await resume.
- ALDC now has strict mappers in `aldc/adapters/naf_execution_control.py` for NAF quiescence and resume receipts. They validate against trusted application context and reject tenant/identity/version/transition mismatches, malformed or naive timestamps, incomplete quiescence and invalid checkpoint metadata.
- ALDC cross-repository contract test `tests/test_naf_execution_control_integration.py` constructs actual NAF receipt value objects, calls their serializers and maps the payloads into ALDC domain objects. The manual workflow now runs both the HTTP ASGI integration and this contract integration against the selected NAF ref.
- Latest ALDC code/test CI [50358939084](https://github.com/Napse-Digital/ALDC/actions/runs/50358939084): **91 tests passed**, 3 tests skipped because the standalone workflow does not install NAF. Final task/state documentation head validation [50359215204](https://github.com/Napse-Digital/ALDC/actions/runs/50359215204) also passed. The new manual combined workflow has not yet been dispatched against the matching NAF branch.
- ALDC ADR-0008, `docs/interfaces/contracts.md`, and `.napse/tasks/CHG-0003-agent-version-transition-control.md` record the lifecycle and adapter contract.
- NAF Draft PR #16: https://github.com/Napse-Digital/napse-agent-framework/pull/16; branch head `6dad7c59352351f48a6dadcfee71388aa0b5d239`. It defines ExecutionControlPort, immutable checkpoint metadata, JSON-safe serializers and trusted tenant-scoped invocation-ledger reconciliation. NAF CI [50358291499](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50358291499): **237 tests passed** and OpenAPI YAML validation passed.
- **Runtime limitation:** NAF still has no generic execution worker, interruption/resume HTTP endpoints or concrete durable checkpoint backend. These PRs establish domain/transport contracts and ALDC mapping, not real execution interruption/resumption. A concrete runtime adapter must prove these behaviors before production use.
- Remaining gates: manually dispatch the combined workflow with NAF ref `feat/version-transition-execution-control` (requires `NAF_REPOSITORY_READ_TOKEN`); implement and prove a concrete runtime execution-control adapter/worker plus durable checkpoint storage. No merge or deploy is performed.


## CHG-0003 — NAF checkpoint repository merged (2026-12-18)

- NAF PR #20 merged to `main` as `b2d6255223cc7de3ffbbe1ef878ae3e052317dbb`; stale NAF PR #17 closed as superseded.
- NAF PR CI [50387856991](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50387856991) and post-merge `main` CI [50387962756](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50387962756): 259 tests passed and OpenAPI YAML validation passed.
- This repository persists checkpoint metadata and one-time resume markers only. Concrete runtime interruption, snapshot byte storage, effect reconciliation and restore remain unproven.
- ALDC's manual combined workflow against NAF `main` remains pending; no dispatch is claimed.


## Estado reconciliado — 2026-12-18 (fonte: GitHub)

Esta seção substitui qualquer status anterior neste arquivo que descreva PRs de transição como Draft ou branches antigas como trabalho ativo.

- ALDC PR #18 foi merged em `main` no commit `a6072754d53bb9bd716f826b25a86a0e0548a5c4`; o trabalho de lifecycle/transition control não está mais em Draft.
- NAF PR #16 (contratos de transição), #18 (critérios de conformidade), #19 (declaração tipada de capacidades) e #20 (repositório SQLite de metadados de checkpoint) estão merged em `main`. NAF PR #17 foi fechado como superseded, não merged.
- NAF main CI após PR #20: [50387962756](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50387962756), 259 testes e validação OpenAPI; validação subsequente de documentação: [50388102736](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50388102736), mesmos resultados.
- ALDC main CI: [50388209578](https://github.com/Napse-Digital/ALDC/actions/runs/50388209578), 91 testes aprovados e 3 skips esperados porque NAF não está instalado no job isolado.
- Não há PRs nem issues abertas nos dois repositórios na verificação de 2026-12-18.
- O workflow manual combinado ALDC→NAF foi aprovado e executado anteriormente para CHG-0010 (run [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975)). A execução atualizada que inclui os contratos de CHG-0003/CHG-0011 ainda não foi despachada contra NAF `main`; não afirmar que foi executada.
- NAF persiste metadados e marcadores de retomada de checkpoint, não bytes de snapshot. Nenhum worker/adaptador concreto demonstrou interrupção real, persistência de snapshot, reconciliação de efeitos e restauração.
- Runtime concreto permanece deliberadamente não selecionado. O harness interno do ALDC não transforma LangGraph/Deep Agents em requisito universal do NAF.

**Fronteira atual:** os contratos e o controle de lifecycle estão implementados e testados; a execução real de transição continua não comprovada. O próximo trabalho framework-neutral deve permanecer no contrato/conformance até que um runtime-alvo seja explicitamente escolhido.
