# ADR-0010 — Durable local persistence for the ALDC Change core

- **Status:** accepted
- **Date:** 2027-01-01
- **Decision owner:** human maintainer
- **Scope:** persistence and identifier allocation for the existing Change-centered domain core

## Context

The ALDC domain core models immutable Projects, Changes, ScopeRevisions, WorkUnits, executions, artifacts, evidence, verifications and authority decisions. Its records and commands are pure and in-memory. That is useful for deterministic domain tests, but it cannot serve as a durable registry or issue canonical identifiers across process restarts.

The Napse Self-Improvement Runtime needs ALDC to create and recover Changes and WorkUnits before implementation can be formally governed. Building a second task/change registry in the product repository would violate the single-authority boundary.

## Decision

1. Preserve the existing pure domain model and commands. Persistence is an adapter, not a rewrite of the domain core.
2. Add a standard-library SQLite repository for the existing ChangeAggregate. It stores a typed JSON representation; it does not use pickle or executable deserialization.
3. Version the database schema through an explicit migration table. Migrations are idempotent and reject a database schema newer than the implementation supports.
4. Persist aggregate revisions and require compare-and-swap (expected_revision) for updates. Blind overwrites of an existing Change are rejected.
5. Add an atomic, database-backed identifier allocator. Identifiers are reserved transactionally, and identifiers found in imported aggregates are registered so later allocation skips them. A reserved identifier can be claimed by the aggregate created with that identifier.
6. Keep the adapter local and synchronous. The initial slice does not add a service, API, CLI, authentication, policy engine, remote database, event broker, or runtime framework.
7. Treat SQLite persistence as durable local storage, not tamper-resistant audit storage, distributed consensus, identity proof, or authorization enforcement. External effects remain default-deny until a trusted authorization boundary is implemented.

## Consequences

- A process can close and reopen the repository without losing Change aggregates or issued identifiers.
- Concurrent writers are serialized by SQLite transactions; application updates additionally require the current aggregate revision.
- The database file location is selected by the host application and must be outside the source repository for operational use.
- Importing historical bootstrap records is an explicit operation. The allocator can avoid only identifiers already registered in its database; it does not scan Markdown or Git history implicitly.
- Database backup, restore operations, multi-process deployment policy, authenticated identity, tamper-evident audit, API hosting and production operations remain separate work.

## Alternatives considered

- **Keep the core in-memory:** rejected because it does not satisfy durable Change registration or identifier allocation.
- **Introduce a server database/service:** rejected for this first slice; it adds deployment and operational dependencies before a demonstrated need.
- **Use pickle:** rejected because loading executable object serialization from a mutable database is an unnecessary code-execution risk and tightly couples storage to Python internals.
- **Use Git documents as the runtime database:** rejected because Markdown records are useful bootstrap evidence but do not provide transactional updates, concurrency control or identifier reservation.

## Approval and implementation boundary

The human maintainer explicitly approved this bounded change in the conversation on 2027-01-01. Approval covers the decision and implementation scope above; it does not authorize production deployment, external effects, identity provisioning or expansion into API/service hosting.
