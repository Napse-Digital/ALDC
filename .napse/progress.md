# ALDC session checkpoint

**Updated:** 2026-12-17 (America/Sao_Paulo)  
**Initiative:** NAPSE Foundation Reconstruction  
**Repository:** https://github.com/Napse-Digital/ALDC  
**Working branch:** codex/aldc-executable-core-p1  
**Current phase:** P1 — minimum executable ALDC domain core  
**Status:** in_progress  
**Active Change:** CHG-0001

## Baseline

Phase 0 was merged into main. Its result is the versioned .napse project context, source map and local task register. The issue tracker remains unconfigured. No runtime capability is inferred from documentation or the skill library.

## P1 objective

Implement a small, deterministic, dependency-free domain core under aldc/core/ for Project, Change, ScopeRevision, WorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification and Approval/AuthorityDecision.

The exact scope, exclusions, acceptance criteria and risk boundary are recorded in [CHG-0001](changes/CHG-0001-aldc-executable-core-p1.md).

## Required execution discipline

- Write behavioral tests before production implementation.
- Run the tests and capture the expected RED result before writing domain code.
- Implement the smallest slice that makes those tests GREEN.
- Run the existing repository validator and full unittest CI.
- Review specification adherence and engineering standards separately.
- Do not merge or release without maintainer review/approval.

## Current handoff

- Work item: [P1 core](tasks/p1-executable-core.md)
- Architecture decision: [ADR-0006](../../docs/architecture/decisions/ADR-0006-initial-executable-domain-core.md)
- Current phase state: tests-first planning completed; production code not started.
