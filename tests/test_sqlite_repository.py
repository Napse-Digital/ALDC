import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from aldc.core import (
    Actor, ActorKind, ChangeAggregate, ChangeRegime, SQLiteChangeRepository,
    RevisionConflict, create_change, create_project,
)


NOW = datetime(2027, 1, 1, 12, 0, tzinfo=timezone.utc)


class SQLiteChangeRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "aldc.sqlite3"
        self.human = Actor("human:maintainer", ActorKind.HUMAN)
        project = create_project(
            project_id="project:aldc", name="ALDC", owner_id=self.human.actor_id,
            created_by=self.human, at=NOW,
        )
        self.aggregate = create_change(
            project, change_id="CHG-LEGACY-0001", regime=ChangeRegime.DELIVERY,
            intent="Persist ALDC Changes", created_by=self.human,
            scope_revision_id="SCOPE-LEGACY-0001",
            included=("aldc/core/**", "tests/**"), excluded=("deployment/**",),
            targets=("repo:Napse-Digital/ALDC",), at=NOW,
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_round_trip_preserves_typed_aggregate_and_events(self):
        with SQLiteChangeRepository(self.database) as repository:
            self.assertEqual(repository.save(self.aggregate), 1)
            restored = repository.get(self.aggregate.change.change_id)
            self.assertIsInstance(restored, ChangeAggregate)
            self.assertEqual(restored, self.aggregate)
            self.assertEqual(restored.events, self.aggregate.events)

    def test_migrations_are_idempotent_across_reopen(self):
        with SQLiteChangeRepository(self.database):
            pass
        with SQLiteChangeRepository(self.database) as repository:
            self.assertEqual(repository.schema_version, 1)
            self.assertEqual(repository.list_change_ids(), ())

    def test_updates_require_expected_revision_and_reject_stale_writes(self):
        with SQLiteChangeRepository(self.database) as repository:
            self.assertEqual(repository.save(self.aggregate), 1)
            with self.assertRaises(RevisionConflict):
                repository.save(self.aggregate)
            self.assertEqual(repository.save(self.aggregate, expected_revision=1), 2)
            with self.assertRaises(RevisionConflict):
                repository.save(self.aggregate, expected_revision=1)
            self.assertEqual(repository.revision(self.aggregate.change.change_id), 2)

    def test_identifier_issuance_is_durable_and_skips_imported_legacy_ids(self):
        with SQLiteChangeRepository(self.database) as repository:
            repository.save(self.aggregate)
            self.assertEqual(repository.issue_identifier("CHG"), "CHG-0001")
            self.assertEqual(repository.issue_identifier("CHG"), "CHG-0002")
        with SQLiteChangeRepository(self.database) as reopened:
            self.assertEqual(reopened.issue_identifier("CHG"), "CHG-0003")

    def test_identifier_allocator_rejects_invalid_prefixes(self):
        with SQLiteChangeRepository(self.database) as repository:
            for prefix in ("", "chg", "A-B", "1ABC", "A" * 17):
                with self.subTest(prefix=prefix), self.assertRaises(ValueError):
                    repository.issue_identifier(prefix)

    def test_project_filter_and_unknown_change(self):
        with SQLiteChangeRepository(self.database) as repository:
            repository.save(self.aggregate)
            self.assertEqual(
                repository.list_change_ids(project_id="project:aldc"),
                ("CHG-LEGACY-0001",),
            )
            self.assertEqual(repository.list_change_ids(project_id="missing"), ())
            self.assertIsNone(repository.get("missing"))
            self.assertIsNone(repository.revision("missing"))

    def test_database_path_is_created_and_store_is_local(self):
        nested = Path(self.temp_dir.name) / "state" / "aldc.sqlite3"
        with SQLiteChangeRepository(nested) as repository:
            repository.save(self.aggregate)
        self.assertTrue(nested.is_file())


if __name__ == "__main__":
    unittest.main()
