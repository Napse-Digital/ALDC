# Improvement roadmap: operational maturity

This roadmap is based on [the maturity comparison](2026-12-16-maturity-comparison.md). It prioritizes operational leverage over adding more lifecycle documentation.

## P0 — Establish repository integrity

**Objective:** prevent the library from silently becoming inconsistent.

- [x] Define skill authoring contract and template.
- [x] Add explicit/implicit invocation metadata.
- [x] Add root glossary and domain-doc configuration.
- [x] Record the library/runtime separation as an ADR.
- [x] Add validator for skill and prompt metadata, catalog completeness and canonical local links.
- [x] Add CI workflow and unit tests for the validator.
- [x] Verify the CI workflow passes on GitHub.
- [ ] Add frontmatter validation for every platform adapter when one is introduced.

**Exit evidence:** GitHub Actions green on pull requests; all catalog and metadata checks pass.

## P1 — Make the engineering flow composable

**Objective:** make common work discoverable and executable without forcing every request through all gates.

- [x] Add explicit grilling, spec, ticket-decomposition and retro skills.
- [x] Configure the router around idea → clarify → spec → tickets → implement → review → retro.
- [x] Define ticket dependency edges and vertical-slice rules.
- [x] Add a prototype skill for questions that cannot be answered reliably in discussion.
- [x] Add a bug-diagnosis skill with a reproducible red feedback loop.
- [ ] Evaluate the flow against one small feature, one bug, one ambiguous request and one multi-session effort.

**Exit evidence:** each scenario selects the smallest correct flow, creates durable artifacts, and preserves human decision authority.

## P2 — Remove duplicate sources of procedure

**Objective:** each behavior has one canonical procedural source.

- [x] Reduce SLDC stage prompts to invocation wrappers that reference the canonical skill for the procedure.
- [x] Keep ALDC stage prompts as proposed until equivalent ALDC skills or executable services exist.
- [ ] Add automated checks that prompt wrappers reference valid skills.
- [ ] Clarify which lifecycle gates are required by risk and which are optional.

**Exit evidence:** no contradictory procedure across prompt, skill and workflow; every wrapper routes to a valid skill or is explicitly standalone.

## P3 — Add skill evaluation and release discipline

**Objective:** treat skills as versioned behavior, not prose files.

- [ ] Add trigger tests: should invoke / should not invoke.
- [ ] Add procedure tests: normal, boundary, adversarial, failure and recovery.
- [ ] Record expected output contracts and required human handoffs.
- [ ] Add a manual or automated eval runner and baseline results.
- [ ] Define promotion from draft → proposed → approved → deprecated → retired.
- [ ] Add changelog and compatibility policy for behavior-breaking skill changes.

**Exit evidence:** promoted skills have owners, reviewed metadata and passing evaluation evidence.

## P4 — Distribution and runtime integration

**Objective:** make approved skills usable across supported agent harnesses without coupling their source to one vendor.

- [ ] Add platform adapters for explicit invocation and tool restrictions.
- [ ] Add install/update mechanism and a lockfile/pinning convention.
- [ ] Add generated manifests/indexes to avoid manually duplicated skill lists.
- [ ] Add consumer version declarations for standards and governance contracts.
- [ ] Keep ALDC runtime, policy enforcement, audit and eval execution in a separate implementation repository.

**Exit evidence:** a clean repository can install a pinned skill set, update it deliberately, and prove which definitions its agent runtime consumes.

## Priority rationale

P0 is implemented and a GitHub Actions run for this PR passed. A subsequent documentation-only update has no separate check run recorded. P1 is partially implemented. P2–P4 remain planned because they need further validation or a concrete consumer/runtime target. No distribution, issue publication or runtime permission was assumed.
