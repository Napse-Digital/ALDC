"""Tests for project-scoped agent registration and Git-backed version activation.

The ALDC record intentionally stores only the currently approved version reference.
Older versions remain recoverable from the project's Git history.
"""
import unittest
from datetime import datetime, timezone

from aldc.core import (
    Actor, ActorKind, DomainError, Project, create_project,
    AgentVersionReference, AgentTransitionReason, AgentQuiescenceReceipt,
    register_agent, begin_agent_version_transition, record_agent_quiescence,
    approve_agent_version_transition, activate_agent_version_transition,
)

NOW = datetime(2026, 12, 18, 12, 0, tzinfo=timezone.utc)


class AgentLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.owner = Actor("human:owner", ActorKind.HUMAN)
        self.project = create_project(
            project_id="project-alpha",
            name="Alpha",
            owner_id=self.owner.actor_id,
            created_by=self.owner,
            at=NOW,
        )

    def version(self, commit="a" * 40):
        semantic_version = {"a": "1.0.0", "c": "2.0.0", "e": "3.0.0"}.get(commit[0], "1.0.0")
        return AgentVersionReference(
            specification_version=semantic_version,
            version_ref=f"github:Napse-Digital/Alpha@{commit}",
            repository="Napse-Digital/Alpha",
            commit_sha=commit,
            specification_path="agents/support/spec.yaml",
            specification_digest="sha256:" + "b" * 64,
        )

    def activate_version(self, registration, candidate, transition_id):
        requested_at = NOW.replace(minute=1)
        pending = begin_agent_version_transition(
            registration,
            transition_id=transition_id,
            reason=(
                AgentTransitionReason.ROLLBACK
                if candidate.commit_sha == "a" * 40
                else AgentTransitionReason.UPDATE
            ),
            target_version=candidate,
            requested_by=self.owner,
            at=requested_at,
        )
        receipt = AgentQuiescenceReceipt(
            agent_id=registration.agent_id,
            tenant_ref="tenant://napse/project-alpha",
            source_specification_version=registration.current_version.specification_version,
            source_version_ref=registration.current_version.version_ref,
            transition_id=transition_id,
            admission_closed=True,
            observed_running_execution_count=0,
            running_execution_count=0,
            checkpoints=(),
            completed_at=requested_at.replace(minute=2),
        )
        quiesced = record_agent_quiescence(pending, receipt)
        approved = approve_agent_version_transition(
            quiesced, approved_by=self.owner, at=requested_at.replace(minute=3)
        )
        activation = activate_agent_version_transition(
            approved, activated_by=self.owner, at=requested_at.replace(minute=4)
        )
        return activation.registration

    def test_registration_issues_project_scoped_agent_identity(self):
        registration = register_agent(
            self.project,
            agent_id="naf_agent_project_alpha_001",
            name="Support",
            definition_ref="github:Napse-Digital/Alpha/agents/support",
            initial_version=self.version(),
            registered_by=self.owner,
            at=NOW,
        )
        self.assertEqual(registration.project_id, self.project.project_id)
        self.assertEqual(registration.agent_id, "naf_agent_project_alpha_001")
        self.assertEqual(registration.current_version, self.version())

    def test_same_definition_in_two_projects_has_distinct_naf_identities(self):
        other = create_project(
            project_id="project-beta",
            name="Beta",
            owner_id=self.owner.actor_id,
            created_by=self.owner,
            at=NOW,
        )
        first = register_agent(
            self.project, agent_id="naf_agent_project_alpha",
            name="Support", definition_ref="github:org/repo/agents/support",
            initial_version=self.version(), registered_by=self.owner, at=NOW,
        )
        second = register_agent(
            other, agent_id="naf_agent_project_beta", name="Support",
            definition_ref="github:org/repo/agents/support",
            initial_version=self.version(), registered_by=self.owner, at=NOW,
        )
        self.assertEqual(first.definition_ref, second.definition_ref)
        self.assertNotEqual(first.agent_id, second.agent_id)
        self.assertNotEqual(first.project_id, second.project_id)

    def test_version_reference_requires_immutable_git_commit_and_digest(self):
        with self.assertRaises(DomainError):
            AgentVersionReference(
                specification_version="1.0.0",
                version_ref="github:org/repo@main",
                repository="org/repo",
                commit_sha="main",
                specification_path="agents/a/spec.yaml",
                specification_digest="sha256:" + "b" * 64,
            )

    def test_approval_is_bound_to_exact_project_agent_and_git_version(self):
        registration = register_agent(
            self.project, agent_id="naf_agent_project_alpha_001",
            name="Support", definition_ref="github:org/repo/agents/support",
            initial_version=self.version(), registered_by=self.owner, at=NOW,
        )
        candidate = self.version("c" * 40)
        activated = self.activate_version(registration, candidate, "transition-update")
        self.assertEqual(activated.current_version, candidate)
        self.assertEqual(activated.project_id, registration.project_id)
        self.assertEqual(activated.agent_id, registration.agent_id)

    def test_approval_does_not_create_a_second_active_version(self):
        registration = register_agent(
            self.project, agent_id="naf_agent_project_alpha_001",
            name="Support", definition_ref="github:org/repo/agents/support",
            initial_version=self.version(), registered_by=self.owner, at=NOW,
        )
        activated = self.activate_version(
            registration, self.version("c" * 40), "transition-single-active"
        )
        self.assertEqual(activated.current_version.commit_sha, "c" * 40)
        self.assertNotEqual(activated.current_version.commit_sha, self.version().commit_sha)

    def test_rollback_is_approval_of_an_existing_git_version_reference(self):
        registration = register_agent(
            self.project, agent_id="naf_agent_project_alpha_001",
            name="Support", definition_ref="github:org/repo/agents/support",
            initial_version=self.version(), registered_by=self.owner, at=NOW,
        )
        updated = self.activate_version(
            registration, self.version("c" * 40), "transition-update-rollback"
        )
        rolled_back = self.activate_version(
            updated, self.version("a" * 40), "transition-rollback"
        )
        self.assertEqual(rolled_back.current_version.commit_sha, "a" * 40)


if __name__ == "__main__":
    unittest.main()
