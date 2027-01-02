# CHG-0012 — Durable Change registry and identifier allocation

**Record type:** bootstrap Change record (versioned documentation; the SQLite runtime adapter is the implementation target)  
**Status:** approved; implementation in progress on a feature branch  
**Regime:** delivery  
**Project:** ALDC  
**Created from:** explicit maintainer request in ChatGPT session, 2027-01-01  
**Execution branch:** feat/aldc-durable-change-registry-v2  
**Risk:** R2 — durable engineering governance records and identifier uniqueness

## Intent

Remove the bootstrap limitation that ALDC can only represent Changes in memory. Provide a small local persistence adapter for the existing Change aggregate and a durable identifier allocator, so ALDC remains the single source of truth for engineering Changes and WorkUnits.

This is a bootstrap Change because the ALDC runtime cannot yet persist its own formal Change records. This Git-backed record preserves the Change-first discipline until the persistence adapter is integrated.

## Approval

The human maintainer explicitly approved the bounded design and implementation in the conversation on 2027-01-01. The approved scope is the SQLite Change repository, typed serialization, schema migration, optimistic concurrency, identifier reservation, tests and documentation described below.

This approval does not authorize API/service hosting, production deployment, external side effects, authentication, policy enforcement or expansion into a distributed control plane.

## Scope revision 1 — approved and frozen

### Included

- A standard-library SQLite repository adapter for the existing immutable ChangeAggregate.
- Typed JSON serialization/deserialization restricted to ALDC domain dataclasses and enums; no pickle.
- Idempotent schema migration tracking and rejection of unsupported newer schemas.
- Durable Change aggregate insert/read/list/update operations.
- Optimistic concurrency: updates require the expected current revision; stale or blind writes fail.
- Atomic identifier reservation with prefix validation and collision avoidance against identifiers already imported into the database.
- Claiming a previously reserved identifier when the corresponding aggregate is persisted.
- Tests for round-trip fidelity, migration idempotency, revision conflicts, identifier allocation, import collision avoidance and local database path creation.
- Public exports and documentation of guarantees and limitations.

### Excluded

- REST, MCP, CLI, UI, FastAPI or service hosting.
- Authentication, trusted actor provisioning, policy evaluation, approvals as an enforcement service, or external effect authorization.
- Remote/distributed databases, queues, event brokers, multi-node coordination or production deployment.
- Tamper-evident audit, digital signatures, backup/restore tooling and retention operations.
- Automatic import of Markdown/Git bootstrap records.
- Changes to the domain model, lifecycle semantics, NAF contracts or product-owned business data.

## Work units (bootstrap decomposition)

| ID | Objective | Acceptance evidence |
|---|---|---|
| CHG-0012-WU-01 | Specify repository behavior with tests before implementation | Tests cover typed round-trip, migration, optimistic concurrency, ID allocation and path behavior |
| CHG-0012-WU-02 | Implement SQLite persistence and typed JSON codec | Existing ChangeAggregate can be saved, closed, reopened and recovered unchanged |
| CHG-0012-WU-03 | Implement atomic identifier reservation and import collision handling | Issued IDs survive reopen; imported IDs are skipped; reserved IDs can be claimed exactly once |
| CHG-0012-WU-04 | Export the adapter and document architecture/security boundaries | Public package imports and ADR/README/roadmap accurately describe capabilities |
| CHG-0012-WU-05 | Validate, review and record integration evidence | Repository validator and complete unittest suite pass; diff reviewed; no production claim |

These rows are the bootstrap decomposition for this Change; they are not yet WorkUnit objects persisted by the ALDC runtime.

## Acceptance criteria

1. A ChangeAggregate round-trips through SQLite with dataclass types, enums, tuples, datetimes and events preserved.
2. Schema initialization is idempotent across repository reopen.
3. The adapter rejects unsupported future schema versions.
4. A new aggregate is inserted at revision 1.
5. Existing aggregates can only be updated with an exact expected revision; stale and blind writes are rejected.
6. Identifier reservation is atomic, durable and unique within the database.
7. Identifiers imported with existing aggregates are reserved and skipped by future allocation.
8. An issued identifier can be claimed by the matching new aggregate; a different entity cannot claim it.
9. The adapter adds no third-party dependency and does not modify pure domain command semantics.
10. The existing domain-core tests and the new persistence tests pass.
11. Documentation does not claim authentication, tamper resistance, distributed consistency, production authorization or service deployment.

## Internal review

- **Requirements review:** pass for the bounded local persistence requirement.
- **Architecture review:** pass; persistence is an adapter around the existing pure aggregate, not a second domain model.
- **Security review:** bounded pass. Typed JSON avoids executable deserialization. SQLite is not tamper-proof and does not authenticate actors or authorize external effects.
- **Operational review:** local single-host database only. Host application owns the database path, backup policy and process lifecycle.

## Implementation evidence

- Test-first specification committed before the persistence module.
- Implementation and validation evidence will be appended after branch CI and review.
- The branch must remain separate from main until the complete diff and test results are verified.

## Residual risks and follow-up

- Historical Markdown bootstrap Changes must be explicitly imported before the allocator can avoid their identifiers. The adapter does not scan Git history.
- SQLite WAL and transactional ID allocation are local database guarantees, not distributed coordination.
- Backup/restore, retention, authenticated authority, tamper-evident audit and service composition remain separate Changes.
- This adapter makes durable domain records possible; it does not by itself provide an ALDC production service or make repository writes an authorized effect.
