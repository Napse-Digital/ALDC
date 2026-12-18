"""Tests for project-scoped agent registration and Git-backed version activation.

The ALDC record intentionally stores only the currently approved version reference.
Older versions remain recoverable from the project's Git history.
"""
import unittest
from datetime import datetime, timezone

from aldc.core import (
    Actor, ActorKind, DomainError, Project, create_project,
    AgentVersionReference, AgentRegistration,
    register_agent, approve_agent_version,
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
        return AgentVersionReference(
            version_ref=f"github:Napse-Digital/Alpha@{commit}",
            repository="Napse-Digital/Alpha",
            commit_sha=commit,
            specification_path="agents/support/spec.yaml",
            specification_digest="sha256:" + "b" * 64,
        )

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
        approved = approve_agent_version(
            registration,
            candidate=candidate,
            approved_by=self.owner,
            at=NOW,
        )
        self.assertEqual(approved.current_version, candidate)
        self.assertEqual(approved.project_id, registration.project_id)
        self.assertEqual(approved.agent_id, registration.agent_id)

    def test_approval_does_not_create_a_second_active_version(self):
        registration = register_agent(
            self.project, agent_id="naf_agent_project_alpha_001",
            name="Support", definition_ref="github:org/repo/agents/support",
            initial_version=self.version(), registered_by=self.owner, at=NOW,
        )
        approved = approve_agent_version(
            registration, candidate=self.version("c" * 40),
            approved_by=self.owner, at=NOW,
        )
        self.assertEqual(approved.current_version.commit_sha, "c" * 40)
        self.assertNotEqual(approved.current_version.commit_sha, self.version().commit_sha)

    def test_rollback_is_approval_of_an_existing_git_version_reference(self):
        registration = register_agent(
            self.project, agent_id="naf_agent_project_alpha_001",
            name="Support", definition_ref="github:org/repo/agents/support",
            initial_version=self.version(), registered_by=self.owner, at=NOW,
        )
        updated = approve_agent_version(
            registration, candidate=self.version("c" * 40),
            approved_by=self.owner, at=NOW,
        )
        rolled_back = approve_agent_version(
            updated, candidate=self.version("a" * 40),
            approved_by=self.owner, at=NOW,
        )
        self.assertEqual(rolled_back.current_version.commit_sha, "a" * 40)


if __name__ == "__main__":
    unittest.main()
