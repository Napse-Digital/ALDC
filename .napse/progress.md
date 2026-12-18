# ALDC session checkpoint

**Updated:** 2026-12-17 (America/Sao_Paulo)  
**Initiative:** NAPSE Foundation Reconstruction  
**Repository:** https://github.com/Napse-Digital/ALDC  
**Working branch:** codex/napse-continuity-phase-zero  
**Current phase:** Phase 0 — documentary consolidation  
**Status:** completed after repository verification
**Phase 0 commit:** 15c6846c9f7820c9e1cb13213ce04ace6b6f6bb6

## Where work stopped before this phase

ALDC had reached a coherent documentary and procedural baseline:
- the SLDC skill library, prompts, templates, glossary, standards and Napse governance documents were in place;
- bootstrap and library validation tooling existed, with tests and a GitHub Actions workflow;
- the integrated lifecycle direction and Change-centered domain model had been documented;
- ADRs clarified the NAF specification/registry boundary, Deep Agents as the ALDC engineering harness, and SLDC plus agent engineering as domains in one lifecycle system.

However, the repository had not yet reached an executable ALDC domain core. The source tree's src/ directory was a placeholder; the domain model, workflow and authority rules were not enforced by a running application/service. The library and validator must not be described as a complete ALDC runtime.

## Current architecture

- ALDC is the engineering lifecycle and control authority. Change is the central unit of governance and may span software, agents, infrastructure and policy.
- SLDC governs software engineering within ALDC; agent lifecycle has specialized phases and evidence while sharing the same core.
- Deep Agents is the engineering harness; LangGraph is the ALDC workflow/runtime orchestration layer; LangChain abstractions are available; LangSmith is optional.
- NAF is a separate agent foundation. NAF defines the agent meta-model and technical identity mechanism/runtime bindings. ALDC owns agent-specific specification values, the canonical agent registry/registration record, lifecycle, qualification, approval and release.
- Chavess is not a required component or upstream authority.
- Napse Digital Desktop is a separate consuming supervision/control-plane surface.

## Phase 0 result

- Added versioned .napse/ context and local task storage.
- Recorded the current ALDC maturity and the exact implementation stop point.
- Linked the NAF destination and the legacy reconstruction inventory.
- Preserved the issue-tracker state as unconfigured; local tasks do not publish GitHub Issues.
- Aligned repository instructions with the new continuity records.

## Next planned workstream

P1 is the minimum executable ALDC lifecycle core: Project, Change, ScopeRevision, WorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification and Approval, with valid transitions, authority/policy decisions and auditable evidence. It must work independently of a running NAF. This work has **not** started in this phase.

## Verification

Documentation-only change. The changed files and task ledger are read back after commit. No claim is made that an ALDC runtime or lifecycle enforcement exists.
