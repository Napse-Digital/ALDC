# ADR-0006 — Initial executable domain core boundary

- **Status:** accepted for the P1 implementation slice; broader domain-model approval remains separate
- **Date:** 2026-12-17
- **Scope:** first executable ALDC domain core
- **Related:** `docs/domain/change-data-model.md`, `docs/architecture/architecture.md`, ADR-0005, CHG-0001

## Context

ALDC has a detailed conceptual Change-centered model but no executable domain package. The first implementation must make core invariants testable without introducing persistence, an API, a workflow engine or a dependency on NAF. The existing repository already uses Python 3.12 and `unittest` for its bootstrap and validator tooling; `aldc/` is an established project location, while `src/` is explicitly reserved for a future migration that requires a separate Change.

## Decision

1. Implement the initial domain package in `aldc/core/`, without relocating existing files.
2. Use Python standard-library types (frozen dataclasses, enums, timezone-aware timestamps and pure domain commands). Do not add third-party runtime dependencies in this slice.
3. Treat Change as the aggregate governance identity. Scope revisions, WorkUnits, execution attempts, artifact references, evidence, verifications and authority decisions belong to that Change.
4. Keep domain operations deterministic and side-effect free. Commands return updated immutable aggregate values; adapters and persistence are later concerns.
5. Preserve prior ScopeRevision, EngineeringExecution, Evidence, Verification and AuthorityDecision records. New scope or retry creates a new record rather than overwriting history.
6. Require exact Change/ScopeRevision binding for evidence, verification and approval.
7. Require explicit RoleAssignment for authority decisions. The domain core rejects agent approval and rejects an independent reviewer who authored the Change.
8. Keep authentication, authorization-provider integration, durable persistence, policy-bundle resolution, gate aggregation, waivers and deployment orchestration outside this initial slice. The core must not claim these are enforced.
9. The same `unittest` runner remains the local/CI validation contract for the first slice.

## Consequences

- Consumers can exercise ALDC domain invariants without a running NAF or external service.
- The core is suitable as a semantic foundation, not yet a standalone service or system of record.
- A later persistence adapter must preserve aggregate atomicity, event history, revision concurrency and append-only semantics.
- A future policy engine can consume and refine the domain records without moving lifecycle authority into the harness.
- A dedicated Change is required before moving the package to `src/`, selecting a database, or adding an execution service.

## Alternatives considered

- Move everything to `src/aldc` immediately: rejected because the repository explicitly reserves `src/` for a future consolidated root and its migration is separately scoped.
- Add SQL/ORM/storage now: rejected because the current domain model explicitly leaves physical persistence open and the first need is executable semantics.
- Start with FastAPI/CLI/LangGraph: rejected because interfaces and orchestration should project over stable domain operations rather than define them.
- Couple the core to NAF or Deep Agents: rejected because ALDC must bootstrap its own development independently.
