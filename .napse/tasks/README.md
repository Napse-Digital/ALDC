# ALDC local task register

Tasks are stored as versioned Markdown under .napse/tasks/ for continuity between sessions. This is a local work register; it does not create a formal ALDC Change/WorkUnit in an executable runtime and does not configure GitHub Issues.

## Status vocabulary

- backlog: known work, not yet ready to start.
- ready: scoped work with prerequisites sufficiently clear.
- in_progress: currently being executed.
- blocked: a named dependency or decision prevents progress.
- done: acceptance criteria have verifiable evidence.
- deferred: intentionally postponed, with a reason.

## Required task information

Each substantial task records a stable ID, title, status, owning repository, parent initiative, outcome, scope/non-goals, dependencies, acceptance criteria, evidence and unresolved decisions.

Use the phase roadmap for ordering and dependency visibility. A local task is not complete merely because a draft or commit exists; link the evidence that satisfies its acceptance criteria.

## Current register

- Phase 0 — completed: phase-0.md
- **P1 minimum executable core — done, merged in PR #10:** [task record](p1-executable-core.md)
- [CHG-0001 bootstrap Change](../../docs/engineering/changes/CHG-0001-aldc-executable-core-p1.md)
- **CHG-0002 NAF agent-foundation adapter — done, merged in PR #11:** [task record](CHG-0002-naf-foundation-adapter.md)
- **CHG-0003 project-scoped agent version transition — in progress; ALDC state machine and NAF contracts under Draft PRs #18/#16:** [task record](CHG-0003-agent-version-transition-control.md)
- **OPS-0002 NAF FastAPI integration runner — done for the in-process ASGI integration; manual run [50335348975](https://github.com/Napse-Digital/ALDC/actions/runs/50335348975) passed:** [task record](OPS-0002-naf-fastapi-integration-runner.md)
- Implementation roadmap: ../../docs/engineering/roadmap.md

The external issue tracker remains unconfigured. Do not infer issue numbers, labels, assignment policy or native blocking relationships.
