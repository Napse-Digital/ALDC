import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone

from aldc.core import (
    Actor, ActorKind, ChangeRegime, DomainError, WorkUnit,
    add_work_unit, create_change, create_project,
)
from aldc.core.targets import (
    AuthorizationGrant, TargetKind, TargetRef, authorize_work_unit_target,
)

NOW = datetime(2026, 12, 29, 12, 0, tzinfo=timezone.utc)


class TargetAuthorizationTests(unittest.TestCase):
    def setUp(self):
        self.human = Actor("human:owner", ActorKind.HUMAN)
        self.agent = Actor("agent:engineering", ActorKind.AGENT)
        self.project = create_project(
            project_id="project", name="Napse", owner_id=self.human.actor_id,
            created_by=self.human, at=NOW,
        )
        self.aggregate = create_change(
            self.project, change_id="change", regime=ChangeRegime.DELIVERY,
            intent="Implement authorized cross-repository engineering",
            created_by=self.human, scope_revision_id="scope-1",
            included=("src/**",), excluded=("secrets/**",),
            targets=("repo:aldc", "repo:naf"), at=NOW,
        )
        self.aggregate = add_work_unit(
            self.aggregate, work_unit_id="wu-aldc", objective="Change ALDC",
            sub_scope=("src/**",), created_by=self.human, at=NOW,
            target_ref="repo:aldc",
        )
        self.unit = self.aggregate.work_units[0]
        self.grant = AuthorizationGrant(
            grant_id="grant-1", principal_id=self.agent.actor_id,
            change_id="change", scope_revision_id="scope-1",
            target_ref="repo:aldc", allowed_actions=("workspace.write", "git.read"),
            issued_by=self.human.actor_id, issued_at=NOW,
            expires_at=NOW + timedelta(hours=1),
        )

    def test_target_ref_is_typed_and_stable(self):
        target = TargetRef(
            target_id="repo:aldc", kind=TargetKind.REPOSITORY,
            provider="github", locator="Napse-Digital/ALDC",
        )
        self.assertEqual(target.kind, TargetKind.REPOSITORY)
        self.assertTrue(target.immutable_revision_required)

    def test_grant_allows_exact_principal_target_scope_action(self):
        authorize_work_unit_target(
            self.aggregate, self.unit, self.grant, principal_id=self.agent.actor_id,
            action="workspace.write", at=NOW + timedelta(minutes=1),
        )

    def test_grant_rejects_other_target(self):
        grant = replace(self.grant, target_ref="repo:naf")
        with self.assertRaisesRegex(DomainError, "target"):
            authorize_work_unit_target(
                self.aggregate, self.unit, grant, principal_id=self.agent.actor_id,
                action="workspace.write", at=NOW,
            )

    def test_grant_rejects_other_principal(self):
        with self.assertRaisesRegex(DomainError, "principal"):
            authorize_work_unit_target(
                self.aggregate, self.unit, self.grant, principal_id="agent:other",
                action="workspace.write", at=NOW,
            )

    def test_grant_rejects_action_not_granted(self):
        with self.assertRaisesRegex(DomainError, "does not allow"):
            authorize_work_unit_target(
                self.aggregate, self.unit, self.grant, principal_id=self.agent.actor_id,
                action="git.push", at=NOW,
            )

    def test_grant_rejects_stale_scope_revision(self):
        grant = replace(self.grant, scope_revision_id="scope-old")
        with self.assertRaisesRegex(DomainError, "stale"):
            authorize_work_unit_target(
                self.aggregate, self.unit, grant, principal_id=self.agent.actor_id,
                action="git.read", at=NOW,
            )

    def test_grant_rejects_out_of_scope_work_unit_target(self):
        unit = replace(self.unit, target_ref="repo:unlisted")
        aggregate = replace(self.aggregate, work_units=(unit,))
        with self.assertRaisesRegex(DomainError, "outside"):
            authorize_work_unit_target(
                aggregate, unit, self.grant, principal_id=self.agent.actor_id,
                action="git.read", at=NOW,
            )

    def test_caller_cannot_mutate_work_unit_target_outside_aggregate(self):
        forged = replace(self.unit, target_ref="repo:naf")
        with self.assertRaisesRegex(DomainError, "canonical"):
            authorize_work_unit_target(
                self.aggregate, forged, self.grant, principal_id=self.agent.actor_id,
                action="git.read", at=NOW,
            )

    def test_grant_expiry_is_enforced(self):
        with self.assertRaisesRegex(DomainError, "expired"):
            authorize_work_unit_target(
                self.aggregate, self.unit, self.grant, principal_id=self.agent.actor_id,
                action="git.read", at=NOW + timedelta(hours=1),
            )

    def test_grant_must_be_issued_before_use(self):
        with self.assertRaisesRegex(DomainError, "not yet valid"):
            authorize_work_unit_target(
                self.aggregate, self.unit, self.grant, principal_id=self.agent.actor_id,
                action="git.read", at=NOW - timedelta(seconds=1),
            )

    def test_unbound_work_unit_cannot_execute_external_effects(self):
        unit = replace(self.unit, target_ref=None)
        aggregate = replace(self.aggregate, work_units=(unit,))
        with self.assertRaisesRegex(DomainError, "must have a target"):
            authorize_work_unit_target(
                aggregate, unit, self.grant, principal_id=self.agent.actor_id,
                action="git.read", at=NOW,
            )


if __name__ == "__main__":
    unittest.main()
