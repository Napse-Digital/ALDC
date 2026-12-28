> Archived from `.napse/tasks/` on 2026-12-28. Historical execution/acceptance record; not a canonical ALDC Change or WorkUnit. The normative Change definition and current roadmap remain under `docs/engineering/`.

# OPS-0002 — Manual NAF FastAPI cross-repository integration runner

**Status:** done — manual runner merged; private checkout and actual adapter integration passed in-process  
**Priority:** integration verification prerequisite  
**Repository:** Napse-Digital/ALDC  
**Related repositories:** Napse-Digital/napse-agent-framework  
**PR:** https://github.com/Napse-Digital/ALDC/pull/15

## Outcome

Provide a guarded GitHub Actions workflow that checks out ALDC and the private NAF repository into sibling directories, installs the NAF test extra, and executes the actual ALDC `NafAgentFoundationAdapter` against the NAF FastAPI application over an in-process ASGI transport.

## Scope

- Add a workflow triggered only by `workflow_dispatch`.
- Allow an explicit NAF branch/tag/commit input, defaulting to `main`.
- Checkout ALDC and NAF into sibling paths.
- Use a dedicated `NAF_REPOSITORY_READ_TOKEN` repository secret only for the NAF checkout.
- Disable checkout credential persistence.
- Install NAF with `[test]` extras and run `tests/test_naf_fastapi_integration.py`.
- Keep normal pull-request and push workflows independent of the cross-repository secret.

## Security boundary

An ALDC repository administrator must configure `NAF_REPOSITORY_READ_TOKEN` with read-only `Contents: read` access to `Napse-Digital/napse-agent-framework` only. A fine-grained token or GitHub App installation token is suitable if limited to that repository and permission. The workflow does not create, reveal, print, or broaden this credential. It exits with an actionable error when the secret is missing.

Do not use a broad personal token or a token with write/admin access for this runner. Do not put credentials into repository files, workflow inputs, artifacts or logs.

## Acceptance criteria

1. [x] Workflow is manual-only; default PR/push CI does not require the NAF credential.
2. [x] Static workflow contract tests were committed before implementation.
3. [x] Workflow checks out the two repositories into sibling directories and installs NAF test dependencies.
4. [x] Workflow executes the actual ALDC adapter-to-NAF-ASGI integration test using unittest discovery.
5. [x] Checkout credential persistence is disabled and secret values are not emitted in logs.
6. [x] Normal ALDC CI remains green without the private NAF credential.
7. [x] Human owner explicitly authorized integration; PR #15 merged as `6fe9a0dbc0a621c5028fef13fd3f914b17d53272`.
8. [x] Administrator configured `NAF_REPOSITORY_READ_TOKEN`; the secret-presence guard and private NAF checkout succeeded. The workflow does not expose the token's configured permission scope.
9. [x] Manual dispatch completed successfully and the actual ALDC adapter integration test passed without skip: 1 test, `OK` ([run 50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975)).

## Tests-first evidence

- Tests-only commit: `ad3eb85c52ce945b07726a9f5bbce004944d4fbd`.
- Expected RED: [50313325924](https://github.com/Napse-Digital/ALDC/actions/runs/50313325924) — 53 previous tests passed; 3 new workflow-contract tests failed because the workflow was absent.
- Implementation commit: `823cfb932f6443bde690b7491eb6fa14678a8917`.
- GREEN: [50313430938](https://github.com/Napse-Digital/ALDC/actions/runs/50313430938) — 56 tests passed; optional integration test skipped in isolated ALDC CI because NAF is not installed.
- Updated skip text: commit `1b2429803b39da5bcc9c712f5b05feb8603723b7`.
- Latest branch CI: [50313603884](https://github.com/Napse-Digital/ALDC/actions/runs/50313603884) — 56 tests passed; optional integration test skipped as expected.

## Merge and post-merge verification

- PR #15 merged into `main` on 2026-12-18 as `6fe9a0dbc0a621c5028fef13fd3f914b17d53272`.
- Post-merge repository validation [50327559389](https://github.com/Napse-Digital/ALDC/actions/runs/50327559389) completed successfully.

## Successful combined integration — 2026-12-18

The manual combined-checkout workflow [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975) completed successfully on 2026-12-18. The secret-presence guard and private NAF checkout succeeded; the workflow installed the NAF test package and ran `test_actual_aldc_adapter_drives_every_naf_operation_over_asgi_http` (not skipped): **1 test, OK**. This verifies the actual ALDC adapter against the NAF FastAPI app through the in-process ASGI transport. The test log includes a non-blocking Starlette deprecation warning for the `httpx` integration with `starlette.testclient`.

This result does not establish a deployed NAF service, network/staging connectivity, production persistence, external audit delivery or production authorization readiness. Token values are not exposed by the workflow; its success confirms usable private-repository read access but does not independently reveal or audit the token's configured permission scope.

The runner is complete for its stated in-process integration purpose. Keep the credential restricted to the NAF repository with `Contents: read`; this minimal-scope recommendation is not independently verifiable from GitHub Actions logs.
