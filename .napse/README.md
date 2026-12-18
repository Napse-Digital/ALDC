# ALDC project memory

This directory stores concise, versioned working context for continuity between engineering sessions.

It is not a second authority for ALDC policy, domain semantics or lifecycle decisions. Normative material remains in the approved or explicitly stated documents under docs/, governance/, standards/ and the repository's architecture decisions. Product and domain documents can be draft or proposed; their status must be respected.

## Contents

- context/project-state.md: what ALDC is, what exists and where implementation stopped.
- context/sources.yaml: repositories and snapshot references used for this handoff.
- changes/: bootstrap Change records until the executable core can record formal Changes.
- tasks/README.md: local task-register convention.
- tasks/phase-0.md: completed continuity/documentation work.
- tasks/p1-executable-core.md: active P1 work item.
- tasks/roadmap.md: the planned route from documentary baseline to executable core.
- progress.md: latest session checkpoint.

## Rules

1. Record facts, decisions, proposals, assumptions and unknowns separately.
2. Link to canonical documents rather than duplicating detailed specifications.
3. Update the state when architecture, implementation or evidence materially changes.
4. Mark a task done only when its acceptance criteria have verifiable evidence.
5. Local tasks are a continuity register, not an ALDC runtime Change/WorkUnit and not a configured external issue tracker.
6. Never store secrets, tokens, credentials or unnecessary personal data.
7. If context conflicts with AGENTS.md, applicable security policies, accepted ADRs, contracts, code or test evidence, the authoritative source prevails.
