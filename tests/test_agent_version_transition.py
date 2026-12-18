"""Tests for approved agent version transitions and checkpoint recovery."""
import unittest
from datetime import datetime, timedelta, timezone

from aldc.core import (
    Actor,
    ActorKind,
    AgentExecutionCheckpointReference,
    AgentExecutionResumeReceipt,
    AgentQuiescenceReceipt,
    AgentTransitionReason,
    DomainError,
    activate_agent_version_transition,
    approve_agent_version_transition,
    begin_agent_version_transition,
    create_project,
    record_agent_execution_resumed,
    record_agent_quiescence,
    register_agent,
    AgentVersionReference,
)

NOW = datetime(2026, 12, 18, 18, 0, tzinfo=timezone.utc)
LATER = NOW + timedelta(minutes=1)


class AgentVersionTransitionTests(unittest.TestCase):
    def setUp(self):
        self.owner = Actor("human:owner", ActorKind.HUMAN)
        self.reviewer = Actor("human:reviewer", ActorKind.HUMAN)
        self.project = create_project(
            project_id="project-alpha",
            name="Alpha",
            owner_id=self.owner.actor_id,
            created_by=self.owner,
            at=NOW,
        )
        self.v1 = self.version("a")
        self.v2 = self.version("b")
        self.registration = register_agent(
            self.project,
            agent_id="naf_agent_project_alpha_001",
            name="Support",
            definition_ref="github:org/repo/agents/support",
            initial_version=self.v1,
            registered_by=self.owner,
            at=NOW,
        )

    def version(self, initial):
        commit = initial * 40
        semantic_version = {"a": "1.0.0", "b": "2.0.0", "e": "3.0.0"}.get(initial, "1.0.0")
        return AgentVersionReference(
            specification_version=semantic_version,
            version_ref=f"github:org/repo@{commit}",
            repository="org/repo",
            commit_sha=commit,
            specification_path="agents/support/spec.yaml",
            specification_digest="sha256:" + "c" * 64,
        )

    def checkpoint(self, *, checkpoint_id="checkpoint-v1-1", version=None, execution="execution-1"):
        version = version or self.v1
        return AgentExecutionCheckpointReference(
            checkpoint_ref=f"naf://checkpoint/{checkpoint_id}",
            execution_ref=f"naf://execution/{execution}",
            agent_id=self.registration.agent_id,
            tenant_ref="tenant://napse/project-alpha",
            specification_version=version.specification_version,
            specification_version_ref=version.version_ref,
            checkpoint_format="naf.execution-checkpoint.v1",
            checkpoint_digest="sha256:" + "d" * 64,
            unresolved_effect_refs=(),
            created_at=LATER,
            interrupted_at=LATER,
        )

    def receipt(self, transition, *, source=None, checkpoints=(), observed=None, running=0, **overrides):
        source = source or self.registration.current_version
        if observed is None:
            observed = len(checkpoints)
        values = {
            "agent_id": self.registration.agent_id,
            "tenant_ref": "tenant://napse/project-alpha",
            "source_specification_version": source.specification_version,
            "source_version_ref": source.version_ref,
            "transition_id": transition.transition_id,
            "admission_closed": True,
            "observed_running_execution_count": observed,
            "running_execution_count": running,
            "checkpoints": tuple(checkpoints),
            "completed_at": LATER + timedelta(seconds=10),
        }
        values.update(overrides)
        return AgentQuiescenceReceipt(**values)

    def begin(self, registration=None, *, transition_id="transition-1", reason=AgentTransitionReason.UPDATE, target=None):
        return begin_agent_version_transition(
            registration or self.registration,
            transition_id=transition_id,
            reason=reason,
            target_version=target or self.v2,
            requested_by=self.owner,
            at=LATER,
        )

    def quiesce(self, registration, *, checkpoints=(), **kwargs):
        active = registration.active_transition
        return record_agent_quiescence(
            registration,
            self.receipt(
                active,
                source=active.source_version,
                checkpoints=checkpoints,
                **kwargs,
            ),
        )

    def approve_and_activate(self, registration, *, approver=None, at=LATER + timedelta(minutes=1)):
        approved = approve_agent_version_transition(
            registration, approved_by=approver or self.owner, at=at,
        )
        return activate_agent_version_transition(
            approved, activated_by=approver or self.owner, at=at + timedelta(seconds=1),
        )

    def test_begin_transition_keeps_current_version_but_blocks_execution(self):
        pending = self.begin()
        self.assertEqual(pending.current_version, self.v1)
        self.assertFalse(pending.execution_enabled)
        self.assertEqual(pending.active_transition.reason, AgentTransitionReason.UPDATE)
        self.assertEqual(pending.active_transition.target_version, self.v2)

    def test_only_one_transition_may_be_active_per_agent_instance(self):
        pending = self.begin()
        with self.assertRaises(DomainError):
            self.begin(pending, transition_id="transition-2", target=self.version("e"))

    def test_transition_requires_a_different_target_version(self):
        with self.assertRaises(DomainError):
            self.begin(target=self.v1)

    def test_approval_is_rejected_before_runtime_quiescence(self):
        pending = self.begin()
        with self.assertRaises(DomainError):
            approve_agent_version_transition(
                pending, approved_by=self.owner, at=LATER,
            )

    def test_quiescence_requires_closed_admission_and_zero_running_executions(self):
        pending = self.begin()
        with self.assertRaises(DomainError):
            self.receipt(
                pending.active_transition,
                admission_closed=False,
                observed_running_execution_count=0,
                running_execution_count=0,
                checkpoints=(),
            )
        with self.assertRaises(DomainError):
            self.receipt(
                pending.active_transition,
                admission_closed=True,
                observed_running_execution_count=1,
                running_execution_count=1,
                checkpoints=(self.checkpoint(),),
            )

    def test_every_running_execution_must_have_one_checkpoint(self):
        pending = self.begin()
        with self.assertRaises(DomainError):
            self.receipt(
                pending.active_transition,
                observed=2,
                running=0,
                checkpoints=(self.checkpoint(),),
            )

    def test_quiescence_rejects_checkpoint_bound_to_another_agent_or_version(self):
        pending = self.begin()
        wrong_agent = self.checkpoint()
        wrong_agent = AgentExecutionCheckpointReference(
            checkpoint_ref=wrong_agent.checkpoint_ref,
            execution_ref=wrong_agent.execution_ref,
            agent_id="naf_agent_" + "f" * 32,
            tenant_ref=wrong_agent.tenant_ref,
            specification_version=wrong_agent.specification_version,
            specification_version_ref=wrong_agent.specification_version_ref,
            checkpoint_format=wrong_agent.checkpoint_format,
            checkpoint_digest=wrong_agent.checkpoint_digest,
            unresolved_effect_refs=(),
            created_at=wrong_agent.created_at,
            interrupted_at=wrong_agent.interrupted_at,
        )
        with self.assertRaises(DomainError):
            self.receipt(pending.active_transition, checkpoints=(wrong_agent,))

        wrong_version = self.checkpoint(version=self.v2)
        with self.assertRaises(DomainError):
            self.receipt(pending.active_transition, checkpoints=(wrong_version,))

    def test_quiescence_rejects_checkpoint_with_same_semantic_version_but_different_git_ref(self):
        pending = self.begin()
        same_semantic_other_commit = AgentVersionReference(
            specification_version=self.v1.specification_version,
            version_ref="github:org/repo@" + "c" * 40,
            repository="org/repo",
            commit_sha="c" * 40,
            specification_path="agents/support/spec.yaml",
            specification_digest="sha256:" + "e" * 64,
        )
        wrong_checkpoint = self.checkpoint(
            version=same_semantic_other_commit,
            checkpoint_id="wrong-immutable-version",
        )
        with self.assertRaises(DomainError):
            self.receipt(
                pending.active_transition,
                checkpoints=(wrong_checkpoint,),
                source=self.v1,
            )

    def test_approval_and_activation_are_separate_and_update_only_after_approval(self):
        checkpoint = self.checkpoint()
        pending = self.quiesce(self.begin(), checkpoints=(checkpoint,))
        approved = approve_agent_version_transition(
            pending, approved_by=self.owner, at=LATER + timedelta(minutes=1),
        )
        self.assertEqual(approved.current_version, self.v1)
        self.assertFalse(approved.execution_enabled)
        self.assertEqual(approved.active_transition.approved_by, self.owner.actor_id)
        activated = activate_agent_version_transition(
            approved, activated_by=self.owner, at=LATER + timedelta(minutes=2),
        )
        self.assertEqual(activated.registration.current_version, self.v2)
        self.assertTrue(activated.registration.execution_enabled)
        self.assertEqual(activated.registration.active_transition, None)
        self.assertEqual(activated.checkpoints_to_resume, ())

    def test_author_and_approver_may_be_the_same_person(self):
        pending = self.quiesce(self.begin(), checkpoints=())
        approved = approve_agent_version_transition(
            pending, approved_by=self.owner, at=LATER + timedelta(seconds=20),
        )
        self.assertEqual(approved.active_transition.requested_by, self.owner.actor_id)
        self.assertEqual(approved.active_transition.approved_by, self.owner.actor_id)

    def test_activation_is_rejected_without_formal_approval(self):
        pending = self.quiesce(self.begin(), checkpoints=())
        with self.assertRaises(DomainError):
            activate_agent_version_transition(
                pending, activated_by=self.owner, at=LATER,
            )

    def test_interruption_records_retain_transition_cause(self):
        pending = self.begin(reason=AgentTransitionReason.UPDATE)
        checkpoint = self.checkpoint()
        pending = self.quiesce(pending, checkpoints=(checkpoint,))
        self.assertEqual(len(pending.execution_interruptions), 1)
        record = pending.execution_interruptions[0]
        self.assertEqual(record.reason, AgentTransitionReason.UPDATE)
        self.assertEqual(record.transition_id, "transition-1")
        self.assertEqual(record.checkpoint_ref, checkpoint.checkpoint_ref)

    def test_rollback_selects_only_unresumed_checkpoints_for_restored_version(self):
        # First update v1 -> v2 interrupts one v1 execution.
        first_checkpoint = self.checkpoint(checkpoint_id="v1-before-update", version=self.v1)
        first_pending = self.quiesce(self.begin(), checkpoints=(first_checkpoint,))
        updated = self.approve_and_activate(first_pending).registration
        self.assertEqual(updated.current_version, self.v2)

        # Rollback v2 -> v1; only the prior v1 checkpoint is eligible to resume.
        rollback = self.begin(
            updated,
            transition_id="rollback-1",
            reason=AgentTransitionReason.ROLLBACK,
            target=self.v1,
        )
        v2_checkpoint = self.checkpoint(
            checkpoint_id="v2-before-rollback", version=self.v2, execution="execution-2"
        )
        rollback = record_agent_quiescence(
            rollback,
            self.receipt(
                rollback.active_transition,
                source=self.v2,
                checkpoints=(v2_checkpoint,),
            ),
        )
        activation = self.approve_and_activate(rollback)
        self.assertEqual(activation.registration.current_version, self.v1)
        self.assertEqual(
            tuple(item.checkpoint_ref for item in activation.checkpoints_to_resume),
            (first_checkpoint.checkpoint_ref,),
        )
        self.assertEqual(
            activation.checkpoints_to_resume[0].specification_version_ref,
            activation.registration.current_version.version_ref,
        )
        self.assertEqual(
            activation.registration.execution_interruptions[-1].reason,
            AgentTransitionReason.ROLLBACK,
        )

    def test_resumed_checkpoint_cannot_be_requested_for_resume_again(self):
        checkpoint = self.checkpoint()
        pending = self.quiesce(self.begin(), checkpoints=(checkpoint,))
        updated = self.approve_and_activate(pending).registration
        rollback = self.begin(
            updated, transition_id="rollback-1",
            reason=AgentTransitionReason.ROLLBACK, target=self.v1,
        )
        rollback = self.quiesce(rollback, checkpoints=())
        activation = self.approve_and_activate(rollback)
        self.assertEqual(activation.checkpoints_to_resume, (checkpoint,))
        resume_receipt = AgentExecutionResumeReceipt(
            checkpoint_ref=checkpoint.checkpoint_ref,
            execution_ref=checkpoint.execution_ref,
            agent_id=checkpoint.agent_id,
            tenant_ref=checkpoint.tenant_ref,
            specification_version=checkpoint.specification_version,
            specification_version_ref=checkpoint.specification_version_ref,
            transition_id="rollback-1",
            resumed_at=LATER + timedelta(minutes=5),
        )
        resumed = record_agent_execution_resumed(activation.registration, resume_receipt)
        self.assertIsNotNone(resumed.execution_interruptions[0].resumed_at)
        with self.assertRaises(DomainError):
            record_agent_execution_resumed(resumed, resume_receipt)

    def test_new_transition_is_blocked_until_restored_version_checkpoints_resume(self):
        checkpoint = self.checkpoint()
        pending_update = self.quiesce(self.begin(), checkpoints=(checkpoint,))
        updated = self.approve_and_activate(pending_update).registration

        rollback = self.begin(
            updated, transition_id="rollback-pending-resume",
            reason=AgentTransitionReason.ROLLBACK, target=self.v1,
        )
        rollback = self.quiesce(rollback, checkpoints=())
        restored = self.approve_and_activate(rollback).registration

        with self.assertRaises(DomainError):
            self.begin(
                restored, transition_id="update-before-resume",
                reason=AgentTransitionReason.UPDATE, target=self.version("e"),
            )

        resume_receipt = AgentExecutionResumeReceipt(
            checkpoint_ref=checkpoint.checkpoint_ref,
            execution_ref=checkpoint.execution_ref,
            agent_id=checkpoint.agent_id,
            tenant_ref=checkpoint.tenant_ref,
            specification_version=checkpoint.specification_version,
            specification_version_ref=checkpoint.specification_version_ref,
            transition_id="rollback-pending-resume",
            resumed_at=LATER + timedelta(minutes=8),
        )
        resumed = record_agent_execution_resumed(restored, resume_receipt)
        next_transition = self.begin(
            resumed, transition_id="update-after-resume",
            reason=AgentTransitionReason.UPDATE, target=self.version("e"),
        )
        self.assertFalse(next_transition.execution_enabled)

    def test_resume_receipt_must_match_semantic_version_even_when_git_ref_matches(self):
        checkpoint = self.checkpoint()
        pending = self.quiesce(self.begin(), checkpoints=(checkpoint,))
        updated = self.approve_and_activate(pending).registration
        rollback = self.begin(
            updated, transition_id="rollback-semantic-version",
            reason=AgentTransitionReason.ROLLBACK, target=self.v1,
        )
        rollback = self.quiesce(rollback, checkpoints=())
        restored = self.approve_and_activate(rollback).registration

        wrong_semantic_version = AgentExecutionResumeReceipt(
            checkpoint_ref=checkpoint.checkpoint_ref,
            execution_ref=checkpoint.execution_ref,
            agent_id=checkpoint.agent_id,
            tenant_ref=checkpoint.tenant_ref,
            specification_version="9.9.9",
            specification_version_ref=checkpoint.specification_version_ref,
            transition_id="rollback-semantic-version",
            resumed_at=LATER + timedelta(minutes=8),
        )
        with self.assertRaises(DomainError):
            record_agent_execution_resumed(restored, wrong_semantic_version)

    def test_resume_receipt_must_match_checkpoint_tenant(self):
        checkpoint = self.checkpoint()
        pending = self.quiesce(self.begin(), checkpoints=(checkpoint,))
        updated = self.approve_and_activate(pending).registration
        rollback = self.begin(
            updated, transition_id="rollback-tenant",
            reason=AgentTransitionReason.ROLLBACK, target=self.v1,
        )
        rollback = self.quiesce(rollback, checkpoints=())
        restored = self.approve_and_activate(rollback).registration

        wrong_tenant = AgentExecutionResumeReceipt(
            checkpoint_ref=checkpoint.checkpoint_ref,
            execution_ref=checkpoint.execution_ref,
            agent_id=checkpoint.agent_id,
            tenant_ref="tenant://another-project",
            specification_version=checkpoint.specification_version,
            specification_version_ref=checkpoint.specification_version_ref,
            transition_id="rollback-tenant",
            resumed_at=LATER + timedelta(minutes=8),
        )
        with self.assertRaises(DomainError):
            record_agent_execution_resumed(restored, wrong_tenant)

    def test_resume_receipt_must_match_active_version_and_checkpoint(self):
        checkpoint = self.checkpoint()
        pending = self.quiesce(self.begin(), checkpoints=(checkpoint,))
        updated = self.approve_and_activate(pending).registration
        rollback = self.begin(
            updated, transition_id="rollback-1",
            reason=AgentTransitionReason.ROLLBACK, target=self.v1,
        )
        rollback = self.quiesce(rollback, checkpoints=())
        restored = self.approve_and_activate(rollback).registration
        wrong = AgentExecutionResumeReceipt(
            checkpoint_ref=checkpoint.checkpoint_ref,
            execution_ref=checkpoint.execution_ref,
            agent_id=checkpoint.agent_id,
            tenant_ref=checkpoint.tenant_ref,
            specification_version=self.v2.specification_version,
            specification_version_ref=self.v2.version_ref,
            transition_id="rollback-1",
            resumed_at=LATER,
        )
        with self.assertRaises(DomainError):
            record_agent_execution_resumed(restored, wrong)


if __name__ == "__main__":
    unittest.main()
