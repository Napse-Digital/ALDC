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

- Work item: [P1 core](tasks/p1-executable-core.md)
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

- Current ALDC main remains `425d75686ad2f509fd375f2d0aae03691ef8146a`; current working branch is `feat/agent-version-transition-control`, latest documented commit `bdea95665bbb3afdfccc533e4bdb1562b0ca9730`. ALDC Draft PR #18: https://github.com/Napse-Digital/ALDC/pull/18.
- ALDC PR #17 is merged; project-scoped identity and immutable Git version references are now on main. PR #18 adds the transition lifecycle to the immutable core: interrupting → quiesced → approved → activated, with a one-current-version pointer and no duplicate ALDC artifact archive.
- Interruption records preserve cause (update/rollback), exact checkpoint descriptors and execution attribution. Checkpoint recovery is exact-version only. Resume receipt must match agent, tenant, execution, checkpoint, active version and the activation that selected it. Pending checkpoints for the current active version block a subsequent transition.
- Tests-first RED [50354720947](https://github.com/Napse-Digital/ALDC/actions/runs/50354720947) failed on the missing transition domain API; the implementation was incrementally corrected through subsequent test runs. Latest branch CI [50355989655](https://github.com/Napse-Digital/ALDC/actions/runs/50355989655) passed **78 tests**, with 1 NAF cross-repository test skipped in the standalone workflow.
- ALDC ADR-0008 and interface contracts updated. Local task record: `.napse/tasks/CHG-0003-agent-version-transition-control.md`.
- NAF Draft PR #16 defines ExecutionControlPort, checkpoint metadata and reconciliation requirements. Latest NAF head `cf5c01d6974ff8157fa156ed21c7c256b4902708`; CI [50354472091](https://github.com/Napse-Digital/napse-agent-framework/actions/runs/50354472091) passed. This is a contract/ports slice only.
- Remaining: actual ALDC→NAF adapter mapping and combined test; a concrete NAF execution-control adapter/worker and durable checkpoint repository. The current branch does not provide live interruption/resume. No production deployment, merge or release is claimed.
