# ALDC project memory

This directory stores concise, versioned working context for continuity between engineering sessions.

It is not a second authority for ALDC policy, domain semantics or lifecycle decisions. Normative material remains in the approved or explicitly stated documents under docs/, governance/, standards/ and the repository's architecture decisions. Product and domain documents can be draft or proposed; their status must be respected.

## Contents

- context/project-state.md: what ALDC is, what exists and where implementation stopped.
- context/sources.yaml: repositories and snapshot references used for this handoff.
- changes/: bootstrap Change records until the executable core can record formal Changes.
- tasks/README.md: local task-register convention.
- tasks/phase-0.md: completed continuity/documentation work.
- tasks/p1-executable-core.md: completed P1 work item and merge evidence.
- tasks/roadmap.md: cross-repository phase roadmap and implementation order.
- progress.md: latest session checkpoint.

## Rules

1. Record facts, decisions, proposals, assumptions and unknowns separately.
2. Link to canonical documents rather than duplicating detailed specifications.
3. Update the state when architecture, implementation or evidence materially changes.
4. Mark a task done only when its acceptance criteria have verifiable evidence.
5. Local tasks are a continuity register, not an ALDC runtime Change/WorkUnit and not a configured external issue tracker.
6. Never store secrets, tokens, credentials or unnecessary personal data.
7. If context conflicts with AGENTS.md, applicable security policies, accepted ADRs, contracts, code or test evidence, the authoritative source prevails.

## Conversational continuation protocol

The product owner may resume work with the short message **"próximo"**. Treat it as authorization to execute the next highest-priority, dependency-unblocked work item in the shared Napse Foundation initiative; do not respond with a generic plan or ask the owner to restate known context.

For every continuation:

1. Read this repository's `AGENTS.md`, this `.napse/README.md`, `.napse/progress.md`, `.napse/context/project-state.md`, `.napse/context/sources.yaml`, `.napse/tasks/README.md`, the roadmap and the active task record. Read the corresponding continuity records in the other repository when the work crosses ALDC/NAF boundaries.
2. Verify the actual GitHub default-branch state, open PRs, branch state, changed files and CI. Reconcile stale notes before relying on them. Code, tests, accepted ADRs/contracts and repository instructions outrank stale progress notes.
3. Continue the active roadmap phase in dependency order. Choose the next ready, unblocked task; do not skip acceptance gates or start backlog phases merely because they are interesting.
4. Do not ask again about decisions already captured in accepted ADRs, contracts, task records or explicit owner instructions. Resolve ordinary implementation details from those sources and the existing codebase.
5. Stop and ask the owner before an unresolved decision that materially changes domain semantics, architecture or authority boundaries, programming language/runtime/framework, required dependency, persistence/queue/provider/IdP/cloud, deployment model, public API/compatibility, security/trust/permission model, product scope, or meaningful cost/risk. State the exact decision and the practical alternatives/trade-offs; do not silently choose or continue past the decision-dependent work.
6. Follow tests-first: write/commit behavioral tests before implementation, capture the expected RED, implement, then run the full relevant suite and required static/schema/security checks. Never weaken assertions or conceal failures to obtain GREEN.
7. Work in small, coherent changes. Update canonical docs/contracts/ADRs where needed. Create or update a PR with scope, exclusions, RED/GREEN evidence and residual risks. Merge only when acceptance criteria and CI pass and no explicit human-approval gate remains; never bypass a repository/ADR/security approval requirement.
8. Do not deploy to production, access production secrets, provision paid/external services, or perform destructive external operations without specific authorization.
9. At handoff, update both repositories' relevant task records, indexes, source references, roadmap and progress checkpoint with actual branch/commit/PR/CI state. Distinguish merged code, local reference implementations, unconfigured integrations and production acceptance. Do not leave stale branch names or statuses.

Ask only the smallest necessary question when an actual decision or blocker is reached. Otherwise, continue execution when the owner says "próximo".
