"""SQLite persistence for the ALDC Change aggregate.

This adapter persists domain facts; it does not authenticate actors, evaluate
policy, authorize external effects, or turn the domain core into a service.
"""

from __future__ import annotations

import json
import re
import sqlite3
import threading
from dataclasses import fields, is_dataclass
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any

from . import models
from .models import ChangeAggregate


_SCHEMA_VERSION = 1
_PAYLOAD_VERSION = 1
_PREFIX = re.compile(r"^[A-Z][A-Z0-9]{0,15}$")
_DATACLASSES = {
    value.__name__: value
    for value in vars(models).values()
    if isinstance(value, type) and is_dataclass(value)
}
_ENUMS = {
    value.__name__: value
    for value in vars(models).values()
    if isinstance(value, type) and issubclass(value, Enum)
}


class PersistenceError(RuntimeError):
    """Raised when ALDC persistence cannot safely complete an operation."""


class RevisionConflict(PersistenceError):
    """Raised when a write is based on a stale or unspecified revision."""


class IdentifierConflict(PersistenceError):
    """Raised when two distinct domain records claim the same identifier."""


def _encode(value: Any) -> Any:
    if isinstance(value, datetime):
        return {"$type": "datetime", "value": value.isoformat()}
    if isinstance(value, Enum):
        return {"$type": "enum", "name": type(value).__name__, "value": value.value}
    if is_dataclass(value) and not isinstance(value, type):
        return {
            "$type": "dataclass",
            "name": type(value).__name__,
            "fields": {item.name: _encode(getattr(value, item.name)) for item in fields(value)},
        }
    if isinstance(value, tuple):
        return {"$type": "tuple", "items": [_encode(item) for item in value]}
    if isinstance(value, list):
        return [_encode(item) for item in value]
    if isinstance(value, dict):
        return {
            "$type": "dict",
            "items": [[_encode(key), _encode(item)] for key, item in value.items()],
        }
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    raise TypeError(f"unsupported ALDC persistence value: {type(value).__name__}")


def _decode(value: Any) -> Any:
    if isinstance(value, list):
        return [_decode(item) for item in value]
    if not isinstance(value, dict) or "$type" not in value:
        return value
    kind = value["$type"]
    if kind == "datetime":
        return datetime.fromisoformat(value["value"])
    if kind == "enum":
        enum_type = _ENUMS.get(value["name"])
        if enum_type is None:
            raise PersistenceError(f"unknown persisted enum: {value['name']}")
        return enum_type(value["value"])
    if kind == "tuple":
        return tuple(_decode(item) for item in value["items"])
    if kind == "dict":
        return {_decode(key): _decode(item) for key, item in value["items"]}
    if kind == "dataclass":
        record_type = _DATACLASSES.get(value["name"])
        if record_type is None:
            raise PersistenceError(f"unknown persisted record: {value['name']}")
        expected = {item.name for item in fields(record_type)}
        supplied = set(value["fields"])
        if supplied != expected:
            raise PersistenceError(
                f"persisted {value['name']} fields do not match this schema"
            )
        return record_type(**{
            name: _decode(item) for name, item in value["fields"].items()
        })
    raise PersistenceError(f"unknown persisted value type: {kind}")


def _aggregate_identifiers(aggregate: ChangeAggregate) -> dict[str, str]:
    records: dict[str, str] = {}

    def add(identifier: str, entity_ref: str) -> None:
        previous = records.get(identifier)
        if previous is not None and previous != entity_ref:
            raise IdentifierConflict(
                f"identifier {identifier!r} is used by both {previous} and {entity_ref}"
            )
        records[identifier] = entity_ref

    add(aggregate.project.project_id, f"project:{aggregate.project.project_id}")
    add(aggregate.change.change_id, f"change:{aggregate.change.change_id}")
    for item in aggregate.scope_revisions:
        add(item.scope_revision_id, f"scope_revision:{item.scope_revision_id}")
    for item in aggregate.work_units:
        add(item.work_unit_id, f"work_unit:{item.work_unit_id}")
    for item in aggregate.executions:
        add(item.execution_id, f"execution:{item.execution_id}")
    for item in aggregate.artifact_references:
        add(item.artifact_ref_id, f"artifact:{item.artifact_ref_id}")
    for item in aggregate.evidence:
        add(item.evidence_id, f"evidence:{item.evidence_id}")
    for item in aggregate.verifications:
        add(item.verification_id, f"verification:{item.verification_id}")
    for item in aggregate.authority_decisions:
        add(item.decision_id, f"authority_decision:{item.decision_id}")
    for item in aggregate.events:
        add(item.event_id, f"event:{item.event_id}")
    return records


class SQLiteChangeRepository:
    """Thread-serialized, optimistic-concurrency SQLite repository.

    A single connection is retained for the repository lifetime. This supports
    both file-backed databases and deterministic in-memory tests.
    """

    def __init__(self, database: str | Path, *, timeout: float = 5.0) -> None:
        self.database = str(database)
        if self.database != ":memory:":
            database_path = Path(self.database).expanduser()
            database_path.parent.mkdir(parents=True, exist_ok=True)
            self.database = str(database_path)
        self._lock = threading.RLock()
        self._connection = sqlite3.connect(
            self.database, timeout=timeout, isolation_level=None,
            check_same_thread=False,
        )
        self._connection.row_factory = sqlite3.Row
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.execute("PRAGMA busy_timeout = 5000")
        if self.database != ":memory:":
            self._connection.execute("PRAGMA journal_mode = WAL")
            self._connection.execute("PRAGMA synchronous = FULL")
        try:
            self._migrate()
        except Exception:
            self._connection.close()
            raise

    @property
    def schema_version(self) -> int:
        with self._lock:
            row = self._connection.execute(
                "SELECT MAX(version) AS version FROM schema_migrations"
            ).fetchone()
            return int(row["version"] or 0)

    def _migrate(self) -> None:
        with self._lock:
            self._connection.execute("BEGIN IMMEDIATE")
            try:
                self._connection.execute(
                    """CREATE TABLE IF NOT EXISTS schema_migrations (
                        version INTEGER PRIMARY KEY,
                        applied_at TEXT NOT NULL
                    )"""
                )
                current = self._connection.execute(
                    "SELECT MAX(version) AS version FROM schema_migrations"
                ).fetchone()["version"]
                current = int(current or 0)
                if current > _SCHEMA_VERSION:
                    raise PersistenceError(
                        f"database schema {current} is newer than supported "
                        f"schema {_SCHEMA_VERSION}"
                    )
                if current < 1:
                    self._connection.execute(
                        """CREATE TABLE change_aggregates (
                            change_id TEXT PRIMARY KEY,
                            project_id TEXT NOT NULL,
                            payload TEXT NOT NULL,
                            revision INTEGER NOT NULL CHECK (revision > 0),
                            created_at TEXT NOT NULL,
                            updated_at TEXT NOT NULL
                        )"""
                    )
                    self._connection.execute(
                        """CREATE INDEX change_aggregates_project_idx
                           ON change_aggregates(project_id, change_id)"""
                    )
                    self._connection.execute(
                        """CREATE TABLE identifier_sequences (
                            prefix TEXT PRIMARY KEY,
                            next_sequence INTEGER NOT NULL CHECK (next_sequence > 0)
                        )"""
                    )
                    self._connection.execute(
                        """CREATE TABLE issued_identifiers (
                            identifier TEXT PRIMARY KEY,
                            prefix TEXT,
                            sequence INTEGER,
                            entity_ref TEXT NOT NULL,
                            issued_at TEXT NOT NULL
                        )"""
                    )
                    self._connection.execute(
                        "INSERT INTO schema_migrations(version, applied_at) VALUES (?, ?)",
                        (1, datetime.now(timezone.utc).isoformat()),
                    )
                self._connection.execute("COMMIT")
            except Exception:
                self._connection.execute("ROLLBACK")
                raise

    def issue_identifier(self, prefix: str) -> str:
        """Atomically reserve a globally unique identifier in this database."""
        if not isinstance(prefix, str) or not _PREFIX.fullmatch(prefix):
            raise ValueError("prefix must be 1-16 uppercase alphanumeric characters")
        with self._lock:
            self._connection.execute("BEGIN IMMEDIATE")
            try:
                row = self._connection.execute(
                    "SELECT next_sequence FROM identifier_sequences WHERE prefix = ?",
                    (prefix,),
                ).fetchone()
                sequence = int(row["next_sequence"]) if row else 1
                while True:
                    identifier = f"{prefix}-{sequence:04d}"
                    exists = self._connection.execute(
                        "SELECT 1 FROM issued_identifiers WHERE identifier = ?",
                        (identifier,),
                    ).fetchone()
                    if exists is None:
                        break
                    sequence += 1
                now = datetime.now(timezone.utc).isoformat()
                self._connection.execute(
                    """INSERT INTO issued_identifiers
                       (identifier, prefix, sequence, entity_ref, issued_at)
                       VALUES (?, ?, ?, ?, ?)""",
                    (identifier, prefix, sequence, f"reserved:{identifier}", now),
                )
                self._connection.execute(
                    """INSERT INTO identifier_sequences(prefix, next_sequence)
                       VALUES (?, ?)
                       ON CONFLICT(prefix) DO UPDATE SET next_sequence = excluded.next_sequence""",
                    (prefix, sequence + 1),
                )
                self._connection.execute("COMMIT")
                return identifier
            except Exception:
                self._connection.execute("ROLLBACK")
                raise

    def save(
        self, aggregate: ChangeAggregate, *, expected_revision: int | None = None
    ) -> int:
        """Insert a new aggregate or compare-and-swap an existing revision."""
        if not isinstance(aggregate, ChangeAggregate):
            raise TypeError("aggregate must be a ChangeAggregate")
        payload = json.dumps(
            {"payload_version": _PAYLOAD_VERSION, "aggregate": _encode(aggregate)},
            ensure_ascii=False, sort_keys=True, separators=(",", ":"),
        )
        identifiers = _aggregate_identifiers(aggregate)
        change_id = aggregate.change.change_id
        project_id = aggregate.project.project_id
        now = datetime.now(timezone.utc).isoformat()
        with self._lock:
            self._connection.execute("BEGIN IMMEDIATE")
            try:
                row = self._connection.execute(
                    "SELECT revision FROM change_aggregates WHERE change_id = ?",
                    (change_id,),
                ).fetchone()
                if row is None:
                    if expected_revision is not None:
                        raise RevisionConflict("cannot update a Change that does not exist")
                    revision = 1
                    self._connection.execute(
                        """INSERT INTO change_aggregates
                           (change_id, project_id, payload, revision, created_at, updated_at)
                           VALUES (?, ?, ?, ?, ?, ?)""",
                        (change_id, project_id, payload, revision, now, now),
                    )
                else:
                    current = int(row["revision"])
                    if expected_revision is None or expected_revision != current:
                        raise RevisionConflict(
                            f"expected revision {expected_revision!r}; current revision is {current}"
                        )
                    revision = current + 1
                    self._connection.execute(
                        """UPDATE change_aggregates
                           SET project_id = ?, payload = ?, revision = ?, updated_at = ?
                           WHERE change_id = ?""",
                        (project_id, payload, revision, now, change_id),
                    )
                for identifier, entity_ref in identifiers.items():
                    existing = self._connection.execute(
                        "SELECT entity_ref FROM issued_identifiers WHERE identifier = ?",
                        (identifier,),
                    ).fetchone()
                    if existing is not None and existing["entity_ref"] == f"reserved:{identifier}":
                        self._connection.execute(
                            "UPDATE issued_identifiers SET entity_ref = ? WHERE identifier = ?",
                            (entity_ref, identifier),
                        )
                    elif existing is not None and existing["entity_ref"] != entity_ref:
                        raise IdentifierConflict(
                            f"identifier {identifier!r} is already reserved by "
                            f"{existing['entity_ref']}"
                        )
                    else:
                        self._connection.execute(
                            """INSERT OR IGNORE INTO issued_identifiers
                               (identifier, prefix, sequence, entity_ref, issued_at)
                               VALUES (?, NULL, NULL, ?, ?)""",
                            (identifier, entity_ref, now),
                        )
                self._connection.execute("COMMIT")
                return revision
            except Exception:
                self._connection.execute("ROLLBACK")
                raise

    def get(self, change_id: str) -> ChangeAggregate | None:
        with self._lock:
            row = self._connection.execute(
                "SELECT payload FROM change_aggregates WHERE change_id = ?",
                (change_id,),
            ).fetchone()
            if row is None:
                return None
            try:
                document = json.loads(row["payload"])
                if document.get("payload_version") != _PAYLOAD_VERSION:
                    raise PersistenceError("unsupported Change payload version")
                aggregate = _decode(document["aggregate"])
            except (ValueError, TypeError, KeyError) as error:
                raise PersistenceError("stored Change aggregate is invalid") from error
            if not isinstance(aggregate, ChangeAggregate):
                raise PersistenceError("stored record is not a ChangeAggregate")
            if aggregate.change.change_id != change_id:
                raise PersistenceError("stored Change identifier does not match its key")
            return aggregate

    def revision(self, change_id: str) -> int | None:
        with self._lock:
            row = self._connection.execute(
                "SELECT revision FROM change_aggregates WHERE change_id = ?",
                (change_id,),
            ).fetchone()
            return int(row["revision"]) if row else None

    def list_change_ids(self, *, project_id: str | None = None) -> tuple[str, ...]:
        with self._lock:
            if project_id is None:
                rows = self._connection.execute(
                    "SELECT change_id FROM change_aggregates ORDER BY change_id"
                ).fetchall()
            else:
                rows = self._connection.execute(
                    """SELECT change_id FROM change_aggregates
                       WHERE project_id = ? ORDER BY change_id""",
                    (project_id,),
                ).fetchall()
            return tuple(row["change_id"] for row in rows)

    def close(self) -> None:
        with self._lock:
            self._connection.close()

    def __enter__(self) -> "SQLiteChangeRepository":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()
