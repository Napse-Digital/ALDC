# Maturity comparison: Engineering Systems Library vs. Matt Pocock

**Assessment date:** 2026-12-16  
**Scope:** public repositories inspected, not the creator's private systems.

## Executive diagnosis

These projects solve different problems and should not be ranked on one universal scale.

- This repository is a **knowledge, process and governance library** for software engineering and agent lifecycles.
- [mattpocock/skills](https://github.com/mattpocock/skills) is an **operational workflow for AI-assisted software engineering**. It turns recurring practices into composable, discoverable, installable skills.
- [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) is a separate **software runtime/library** for running coding agents in sandboxes. It is not merely another skill collection.

The main gap is not that this repository lacks more lifecycle documentation. It is that the current library has not yet converted its definitions into an observable, repeatable engineering workflow with automated quality checks, repository-specific configuration, explicit invocation semantics and distribution.

## Evidence snapshot

| Dimension | This repository (main, before this improvement branch) | mattpocock/skills | mattpocock/sandcastle |
|---|---|---|---|
| Primary purpose | SLDC/ALDC, governance, standards and reusable procedures | Agent-assisted engineering workflows | Sandboxed coding-agent execution library |
| Repository tree | 109 entries | 333 entries | 849 entries |
| Skills | 14 SKILL.md files | Multiple curated buckets; 28+ published engineering/productivity skills and additional experimental skills | Not a skill library |
| Lifecycle | SLDC and ALDC documented | Idea → grilling → spec → tickets → implementation → review → retro | Run/session/sandbox lifecycle in code and docs |
| Domain model | No root glossary or ADR directory found | Root GLOSSARY.md, ADRs and domain-modeling skill | Product/API concepts documented in guide |
| Invocation model | No explicit-vs-implicit convention | User-invoked vs. model-invoked is explicit and mapped to harnesses | API-driven |
| Per-repository setup | No repo-specific agent setup config | Setup skill records issue tracker, triage labels and domain docs | Config and provider APIs |
| Quality automation | No workflow or test suite found in the repository tree | GitHub Actions frontmatter check and repository conventions | Tests, CI workflows, typecheck/build/test commands |
| Distribution | Git repository, manual references | Claude plugin, Codex/Copilot/Gemini/skills.sh install paths and update guidance | TypeScript package/library with provider integrations |
| Runtime enforcement | Not implemented here; explicitly out of scope | Skills are instructions, not a runtime | Actual sandbox execution and provider adapters |

Repository counts are tree entries from GitHub's recursive tree API at the assessment date. They are not code-quality scores. The skills repository's GitHub popularity is evidence of adoption, not proof of engineering correctness.

## Maturity by capability

Scale: 1 = absent/incipient, 3 = documented and partially operational, 5 = repeatable and evidenced. Ratings are comparative judgments based on public repository artifacts, not an external audit.

| Capability | This repository | Matt's skills | Diagnosis |
|---|---:|---:|---|
| Clear scope and conceptual separation | 4 | 5 | Our SLDC/ALDC/governance distinction is useful; Matt's skill boundaries and flow are more operationally precise. |
| Workflow composition | 2 | 5 | We describe gates; Matt maps entrypoints, branches, on-ramps, handoffs and context hygiene. |
| Skill discoverability and invocation | 2 | 5 | We have a catalog, but lacked invocation classes and a maintained router. |
| Domain language and decision capture | 1 | 5 | We lacked a glossary and ADR consumer discipline. |
| Repository-specific setup | 1 | 5 | Issue tracker, labels and docs layout were not configured as explicit consumer settings. |
| Test-first and code review discipline | 3 | 5 | We have TDD and review skills; Matt adds agreed seams and independent Standards/Spec review axes. |
| Continuous validation | 1 | 4 | Our documents had no CI guardrail for metadata or catalog integrity. |
| Distribution and update lifecycle | 1 | 5 | We had no install/update mechanism or platform adapters. |
| Security/governance breadth | 4 | 3 | Our library covers broader risk, security, crypto-agility and ALDC governance. This is breadth of documented controls, not proof of enforcement. |
| Agent runtime implementation | 1 | N/A in skills repo; 4 in Sandcastle | Sandcastle is a separate code product with executable sandbox/provider abstractions, tests and CI. |

## What Matt's project does especially well

### 1. It models the user's actual engineering journey

The ask-matt router describes the main flow and on-ramps. It routes work rather than asking the agent to load every skill or forcing every request through a heavyweight lifecycle.

The flow includes:
- Grill and domain clarification.
- Prototype when conversation cannot settle a question.
- Spec and dependency-aware tickets for multi-session work.
- TDD implementation in bounded units.
- Independent review against standards and spec.
- PR evidence and merge-risk summary.
- Retro that improves the agent environment.

### 2. It separates orchestration from reusable discipline

User-invoked skills are entrypoints. Model-invoked skills are specialist procedures. This reduces accidental execution of high-agency workflows while keeping technical practices composable.

### 3. It treats domain knowledge as working infrastructure

The glossary is a vocabulary source, not a scratchpad. ADRs preserve consequential decisions. Skills read those sources and update them at the moment a decision becomes clear.

### 4. It configures each consuming repository

The setup skill discovers the repo's tracker, label vocabulary and domain-doc layout rather than assuming one global workflow. The user can choose GitHub, GitLab, local files or another tracker.

### 5. It closes the feedback loop

The retro inspects actual session evidence and prefers deterministic checks for mechanical errors. The repo has CI for frontmatter validation and explicit rules to keep skill indexes, plugin manifests and docs synchronized.

## What this repository does better or differently

- Broader lifecycle coverage: SLDC plus ALDC rather than software engineering alone.
- Explicit separation between skills, prompts, standards, contracts, templates and runtime enforcement.
- More explicit security and cryptographic migration concerns.
- Napse governance can express cross-product invariants, not just coding workflow preferences.

These are valuable differentiators. The risk is allowing breadth to outrun execution maturity.

## Structural weaknesses found

1. **Parallel sources of procedure:** stage prompts and stage skills overlap. A future change can update one and leave the other stale.
2. **No operational router:** the orchestrator lists lifecycle steps but does not yet map request shapes to small flows such as grill → spec → tickets → implement → review → retro.
3. **No invocation contract:** agents cannot distinguish explicit entrypoints from automatically applicable specialist skills.
4. **No durable domain memory:** no canonical glossary/ADR consumer convention existed.
5. **No consumer configuration:** tracker and labels were not explicitly configured.
6. **No deterministic repository guardrail:** malformed metadata, missing catalog entries and broken entrypoint links could merge unnoticed.
7. **No skill evaluation corpus:** templates mention evaluation, but no test cases or regression runner existed.
8. **No distribution contract:** the library did not provide a supported installation/update path or platform-specific invocation adapters.
9. **ALDC is a design, not an executable lifecycle:** no agent manifest validator, eval runner, policy enforcement or runtime integration exists here.

## Strategic conclusion

Do not expand the number of stages or standards yet. The highest-leverage move is to make the existing library operational:

1. Establish domain language, ADRs and repo-specific agent configuration.
2. Separate explicit entrypoints from implicitly invoked specialist skills.
3. Add the idea-to-ship flow and dependency-aware tickets.
4. Add deterministic CI checks for library integrity.
5. Evaluate skills and prompts with representative cases.
6. Add platform distribution only after the portable skill contracts stabilize.
7. Treat executable ALDC as a separate runtime project, consuming versioned contracts from this repository.

This is a maturity transition from **documented engineering framework** to **operational engineering system**.
