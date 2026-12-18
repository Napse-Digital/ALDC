import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone

from aldc.core import (
    Actor, ActorKind, Approval, ArtifactKind, ArtifactReference, ArtifactRelation, ChangeAggregate,
    AuthorityAction, AuthorityRole, ChangeRegime, ChangeState, DecisionOutcome,
    DomainError, EngineeringExecution, Evidence, EvidenceMethod, ExecutionStatus, RoleAssignment,
    Verification, VerificationOutcome, WorkUnitState, add_evidence, add_work_unit,
    attach_artifact, complete_change, complete_work_unit, create_change,
    create_project, finish_execution, is_verification_current,
    promote_exploratory_change, record_authority_decision, record_verification,
    revise_scope, set_work_unit_dependencies, start_execution, transition_change,
)

NOW = datetime(2026, 12, 17, 12, 0, tzinfo=timezone.utc)
LATER = NOW + timedelta(minutes=5)


class DomainCoreTests(unittest.TestCase):
    def setUp(self):
        self.human = Actor("human:alice", ActorKind.HUMAN)
        self.reviewer = Actor("human:bob", ActorKind.HUMAN)
        self.agent = Actor("agent:builder", ActorKind.AGENT)
        self.project = create_project(
            project_id="project-1", name="ALDC", owner_id="human:alice",
            created_by=self.human, at=NOW,
        )

    def change(self, regime=ChangeRegime.DELIVERY, change_id="change-1"):
        return create_change(
            self.project, change_id=change_id, regime=regime,
            intent="Implement the minimum executable ALDC core",
            created_by=self.human, scope_revision_id=f"{change_id}-scope-1",
            included=("aldc/core/**", "tests/**"), excluded=("deployment/**",),
            targets=("repo:Napse-Digital/ALDC",), at=NOW,
        )

    def begin_change(self, aggregate):
        at = aggregate.events[-1].occurred_at + timedelta(seconds=1)
        aggregate = transition_change(
            aggregate, ChangeState.PENDING, actor=self.human, at=at
        )
        aggregate = transition_change(
            aggregate, ChangeState.RUNNING, actor=self.human,
            at=at + timedelta(seconds=1),
        )
        return aggregate, at + timedelta(seconds=2)

    def artifact(self, aggregate, artifact_id="artifact-1", recorded_at=LATER):
        return ArtifactReference(
            artifact_ref_id=artifact_id, change_id=aggregate.change.change_id,
            kind=ArtifactKind.COMMIT, provider="github", external_id="abc123",
            uri="https://github.com/Napse-Digital/ALDC/commit/abc123",
            digest="sha256:abc123", relation=ArtifactRelation.IMPLEMENTS,
            scope_revision_id=aggregate.current_scope_revision.scope_revision_id,
            recorded_by=self.human.actor_id, recorded_at=recorded_at,
        )

    def evidence(self, aggregate, artifact_id="artifact-1", evidence_id="evidence-1",
                 collected_at=LATER):
        return Evidence(
            evidence_id=evidence_id, change_id=aggregate.change.change_id,
            method=EvidenceMethod.TEST_EXECUTION, producer="python-unittest",
            artifact_ref_id=artifact_id, subject_ref="commit:abc123",
            scope_revision_id=aggregate.current_scope_revision.scope_revision_id,
            collected_at=collected_at, limitations=("Unit tests only.",),
            integrity_digest="sha256:evidence",
        )

    def verification(self, aggregate, evidence_ids=("evidence-1",), work_unit_id=None,
                     verification_id="verification-1", scope_revision_id=None,
                     created_at=LATER):
        return Verification(
            verification_id=verification_id, change_id=aggregate.change.change_id,
            scope_revision_id=scope_revision_id or aggregate.current_scope_revision.scope_revision_id,
            claim="The scoped behavior satisfies its acceptance criteria.",
            criteria="All required assertions pass for this exact scope revision.",
            method="deterministic test review", executor_id="human:bob",
            outcome=VerificationOutcome.SATISFIED, evidence_ids=evidence_ids,
            created_at=created_at, work_unit_id=work_unit_id,
        )

    def assignment(self, actor, role, valid_until=None):
        return RoleAssignment(
            assignment_id=f"assignment-{actor.actor_id}", project_id=self.project.project_id,
            actor_id=actor.actor_id, role=role, granted_by="human:owner",
            valid_from=NOW - timedelta(days=1), valid_until=valid_until,
        )

    def approval(self, aggregate, actor=None, decided_at=LATER):
        actor = actor or self.reviewer
        return Approval(
            decision_id="decision-1", project_id=self.project.project_id,
            change_id=aggregate.change.change_id,
            scope_revision_id=aggregate.current_scope_revision.scope_revision_id,
            actor_id=actor.actor_id, actor_kind=actor.kind,
            role=AuthorityRole.ACCEPTANCE, action=AuthorityAction.ACCEPT_CHANGE,
            outcome=DecisionOutcome.APPROVED,
            reason="Reviewed the current scope and its evidence.", decided_at=decided_at,
        )

    def verified_work_unit(self, aggregate, work_unit_id="wu-1"):
        if not any(unit.work_unit_id == work_unit_id for unit in aggregate.work_units):
            aggregate = add_work_unit(
                aggregate, work_unit_id=work_unit_id, objective="Implement domain behavior",
                sub_scope=("aldc/core/**",), created_by=self.human, at=LATER,
            )
        aggregate, execution_at = self.begin_change(aggregate)
        aggregate = start_execution(
            aggregate, work_unit_id=work_unit_id, execution_id=f"{work_unit_id}-exec-1",
            actor=self.agent, at=execution_at,
        )
        finished_at = execution_at + timedelta(minutes=1)
        aggregate = finish_execution(
            aggregate, execution_id=f"{work_unit_id}-exec-1", actor=self.agent,
            outcome=ExecutionStatus.SUCCEEDED, at=finished_at,
        )
        artifact = self.artifact(
            aggregate, f"{work_unit_id}-artifact",
            recorded_at=finished_at + timedelta(minutes=1),
        )
        aggregate = attach_artifact(aggregate, artifact)
        evidence = self.evidence(
            aggregate, artifact.artifact_ref_id, f"{work_unit_id}-evidence",
            collected_at=finished_at + timedelta(minutes=2),
        )
        aggregate = add_evidence(aggregate, evidence)
        verification = self.verification(
            aggregate, (evidence.evidence_id,), work_unit_id,
            f"{work_unit_id}-verification",
            created_at=finished_at + timedelta(minutes=3),
        )
        aggregate = record_verification(aggregate, verification, actor=self.reviewer)
        return complete_work_unit(
            aggregate, work_unit_id=work_unit_id, actor=self.human,
            at=finished_at + timedelta(minutes=4),
        )

    def test_domain_records_reject_empty_identifiers_and_naive_timestamps(self):
        with self.assertRaises(DomainError):
            Actor(" ", ActorKind.HUMAN)
        with self.assertRaises(DomainError):
            create_project(
                project_id="project-naive", name="ALDC", owner_id="human:alice",
                created_by=self.human, at=datetime(2026, 12, 17, 12, 0),
            )

    def test_terminal_execution_requires_a_valid_finished_state(self):
        with self.assertRaises(DomainError):
            EngineeringExecution(
                execution_id="exec-invalid", change_id="change-1",
                work_unit_id="wu-1", scope_revision_id="change-1-scope-1",
                attempt=1, actor_id=self.agent.actor_id,
                status=ExecutionStatus.FAILED, started_at=NOW,
            )
        with self.assertRaises(DomainError):
            EngineeringExecution(
                execution_id="exec-time-reversed", change_id="change-1",
                work_unit_id="wu-1", scope_revision_id="change-1-scope-1",
                attempt=1, actor_id=self.agent.actor_id,
                status=ExecutionStatus.SUCCEEDED, started_at=NOW,
                finished_at=NOW - timedelta(seconds=1),
            )

    def test_project_and_change_creation_include_initial_scope_revision(self):
        aggregate = self.change()
        self.assertEqual(aggregate.project, self.project)
        self.assertEqual(aggregate.change.project_id, self.project.project_id)
        self.assertEqual(aggregate.change.lifecycle_state, ChangeState.PLANNED)
        self.assertEqual(aggregate.current_scope_revision.sequence, 1)

    def test_scope_revisions_append_and_invalidate_old_verification_without_erasing_it(self):
        aggregate = self.change()
        aggregate = attach_artifact(aggregate, self.artifact(aggregate))
        aggregate = add_evidence(aggregate, self.evidence(aggregate))
        verification = self.verification(aggregate)
        aggregate = record_verification(aggregate, verification, actor=self.reviewer)
        self.assertTrue(is_verification_current(aggregate, verification.verification_id))
        aggregate = revise_scope(
            aggregate, scope_revision_id="change-1-scope-2",
            included=("aldc/core/**", "tests/**"), excluded=("deploy/**",),
            targets=("repo:Napse-Digital/ALDC",), snapshot_digest="sha256:new",
            reason="Scope expanded.", actor=self.human, at=LATER + timedelta(minutes=1),
        )
        self.assertEqual(len(aggregate.scope_revisions), 2)
        self.assertEqual(aggregate.current_scope_revision.sequence, 2)
        self.assertFalse(is_verification_current(aggregate, verification.verification_id))
        self.assertEqual(aggregate.verifications[0], verification)

    def test_scope_revision_reopens_completed_work_units_and_preserves_execution_history(self):
        aggregate = self.verified_work_unit(self.change())
        previous_execution = aggregate.executions[0]
        previous_verification = aggregate.verifications[0]
        at = aggregate.events[-1].occurred_at + timedelta(seconds=1)

        aggregate = revise_scope(
            aggregate, scope_revision_id="change-1-scope-2",
            included=("aldc/core/**", "tests/**", "docs/**"),
            excluded=("deployment/**",), targets=("repo:Napse-Digital/ALDC",),
            snapshot_digest="sha256:expanded", reason="The accepted scope expanded.",
            actor=self.human, at=at,
        )

        self.assertEqual(aggregate.work_units[0].state, WorkUnitState.READY)
        self.assertEqual(aggregate.executions[0], previous_execution)
        self.assertEqual(aggregate.executions[0].scope_revision_id, "change-1-scope-1")
        self.assertEqual(aggregate.verifications[0], previous_verification)
        self.assertFalse(is_verification_current(aggregate, previous_verification.verification_id))

    def test_scope_revision_is_rejected_while_an_execution_is_running(self):
        aggregate = add_work_unit(
            self.change(), work_unit_id="wu-1", objective="Implement",
            sub_scope=("aldc/core/**",), created_by=self.human, at=LATER,
        )
        aggregate, execution_at = self.begin_change(aggregate)
        aggregate = start_execution(
            aggregate, work_unit_id="wu-1", execution_id="exec-running",
            actor=self.agent, at=execution_at,
        )
        with self.assertRaises(DomainError):
            revise_scope(
                aggregate, scope_revision_id="change-1-scope-2",
                included=("aldc/core/**", "tests/**"), excluded=("deployment/**",),
                targets=("repo:Napse-Digital/ALDC",), snapshot_digest="sha256:changed",
                reason="Attempted to revise scope during execution.",
                actor=self.human, at=execution_at + timedelta(minutes=1),
            )

    def test_exploratory_promotion_creates_a_new_delivery_change(self):
        source = self.change(ChangeRegime.EXPLORATORY)
        source = transition_change(source, ChangeState.PENDING, actor=self.human, at=LATER)
        source = transition_change(
            source, ChangeState.RUNNING, actor=self.human, at=LATER + timedelta(minutes=1)
        )
        source = complete_change(source, actor=self.human, at=LATER + timedelta(minutes=2))
        promoted = promote_exploratory_change(
            source, change_id="change-2", scope_revision_id="change-2-scope-1",
            intent="Deliver the validated result", created_by=self.human,
            at=LATER + timedelta(minutes=3),
        )
        self.assertEqual(source.change.lifecycle_state, ChangeState.COMPLETED)
        self.assertEqual(promoted.change.regime, ChangeRegime.DELIVERY)
        self.assertEqual(promoted.change.derived_from, source.change.change_id)
        self.assertNotEqual(promoted.change.change_id, source.change.change_id)

    def test_work_unit_dependencies_reject_missing_nodes_and_cycles(self):
        aggregate = add_work_unit(
            self.change(), work_unit_id="wu-a", objective="First",
            sub_scope=("a.py",), created_by=self.human, at=LATER,
        )
        aggregate = add_work_unit(
            aggregate, work_unit_id="wu-b", objective="Second",
            sub_scope=("b.py",), created_by=self.human, dependencies=("wu-a",), at=LATER,
        )
        with self.assertRaises(DomainError):
            set_work_unit_dependencies(
                aggregate, work_unit_id="wu-a", dependencies=("missing",),
                actor=self.human, at=LATER,
            )
        with self.assertRaises(DomainError):
            set_work_unit_dependencies(
                aggregate, work_unit_id="wu-a", dependencies=("wu-b",),
                actor=self.human, at=LATER,
            )

    def test_work_unit_cannot_execute_before_dependencies_are_completed(self):
        aggregate = add_work_unit(
            self.change(), work_unit_id="wu-a", objective="Prerequisite",
            sub_scope=("a.py",), created_by=self.human, at=LATER,
        )
        aggregate = add_work_unit(
            aggregate, work_unit_id="wu-b", objective="Dependent",
            sub_scope=("b.py",), created_by=self.human, dependencies=("wu-a",), at=LATER,
        )
        aggregate, execution_at = self.begin_change(aggregate)
        with self.assertRaises(DomainError):
            start_execution(
                aggregate, work_unit_id="wu-b", execution_id="exec-b",
                actor=self.agent, at=execution_at,
            )

    def test_failed_attempt_is_preserved_and_retry_is_a_new_execution(self):
        aggregate = add_work_unit(
            self.change(), work_unit_id="wu-1", objective="Implement",
            sub_scope=("aldc/core/**",), created_by=self.human, at=LATER,
        )
        aggregate, execution_at = self.begin_change(aggregate)
        aggregate = start_execution(
            aggregate, work_unit_id="wu-1", execution_id="exec-1",
            actor=self.agent, at=execution_at,
        )
        failed_at = execution_at + timedelta(minutes=1)
        aggregate = finish_execution(
            aggregate, execution_id="exec-1", actor=self.agent,
            outcome=ExecutionStatus.FAILED, at=failed_at,
            failure_summary="Expected behavior is absent.",
        )
        aggregate = start_execution(
            aggregate, work_unit_id="wu-1", execution_id="exec-2",
            actor=self.agent, at=failed_at + timedelta(seconds=1), retry_of="exec-1",
        )
        self.assertEqual(len(aggregate.executions), 2)
        self.assertEqual(aggregate.executions[0].status, ExecutionStatus.FAILED)
        self.assertEqual(aggregate.executions[1].retry_of, "exec-1")
        self.assertEqual(aggregate.executions[1].attempt, 2)

    def test_retry_must_reference_the_latest_failed_attempt(self):
        aggregate = add_work_unit(
            self.change(), work_unit_id="wu-1", objective="Implement",
            sub_scope=("aldc/core/**",), created_by=self.human, at=LATER,
        )
        aggregate, execution_at = self.begin_change(aggregate)
        aggregate = start_execution(
            aggregate, work_unit_id="wu-1", execution_id="exec-1",
            actor=self.agent, at=execution_at,
        )
        failed_at = execution_at + timedelta(minutes=1)
        aggregate = finish_execution(
            aggregate, execution_id="exec-1", actor=self.agent,
            outcome=ExecutionStatus.FAILED, at=failed_at,
            failure_summary="failed",
        )
        with self.assertRaises(DomainError):
            start_execution(
                aggregate, work_unit_id="wu-1", execution_id="exec-2",
                actor=self.agent, at=failed_at + timedelta(seconds=1),
                retry_of="wrong-execution",
            )

    def test_artifact_and_evidence_must_belong_to_the_same_change_and_scope(self):
        aggregate = self.change()
        foreign_artifact = ArtifactReference(
            artifact_ref_id="foreign", change_id="another-change",
            kind=ArtifactKind.COMMIT, provider="github", external_id="foreign",
            uri="https://example.test/foreign", digest="sha256:foreign",
            relation=ArtifactRelation.IMPLEMENTS,
            scope_revision_id=aggregate.current_scope_revision.scope_revision_id,
            recorded_by=self.human.actor_id, recorded_at=LATER,
        )
        with self.assertRaises(DomainError):
            attach_artifact(aggregate, foreign_artifact)
        aggregate = attach_artifact(aggregate, self.artifact(aggregate))
        with self.assertRaises(DomainError):
            add_evidence(aggregate, self.evidence(aggregate, "not-attached", "bad-evidence"))

    def test_satisfied_verification_requires_evidence(self):
        aggregate = self.change()
        with self.assertRaises(DomainError):
            record_verification(
                aggregate, self.verification(aggregate, evidence_ids=()), actor=self.reviewer
            )

    def test_verification_for_old_scope_cannot_be_recorded_on_current_scope(self):
        aggregate = self.change()
        aggregate = revise_scope(
            aggregate, scope_revision_id="change-1-scope-2",
            included=("aldc/core/**",), excluded=(), targets=(),
            snapshot_digest="sha256:new", reason="Scope changed.",
            actor=self.human, at=LATER,
        )
        stale = self.verification(
            aggregate, scope_revision_id="change-1-scope-1"
        )
        with self.assertRaises(DomainError):
            record_verification(aggregate, stale, actor=self.reviewer)

    def test_work_unit_requires_successful_execution_and_current_verification(self):
        aggregate = add_work_unit(
            self.change(), work_unit_id="wu-1", objective="Implement",
            sub_scope=("aldc/core/**",), created_by=self.human, at=LATER,
        )
        with self.assertRaises(DomainError):
            complete_work_unit(aggregate, work_unit_id="wu-1", actor=self.human, at=LATER)
        aggregate = self.verified_work_unit(aggregate, "wu-1")
        self.assertEqual(aggregate.work_units[0].state, WorkUnitState.COMPLETED)

    def test_agent_cannot_approve_even_with_acceptance_role_assignment(self):
        aggregate = self.change()
        assignment = self.assignment(self.agent, AuthorityRole.ACCEPTANCE)
        with self.assertRaises(DomainError):
            record_authority_decision(
                aggregate, self.approval(aggregate, self.agent), assignment
            )

    def test_independent_reviewer_cannot_be_an_author_of_the_change(self):
        aggregate = self.change()
        assignment = self.assignment(self.human, AuthorityRole.INDEPENDENT_REVIEWER)
        review = Approval(
            decision_id="review-1", project_id=self.project.project_id,
            change_id=aggregate.change.change_id,
            scope_revision_id=aggregate.current_scope_revision.scope_revision_id,
            actor_id=self.human.actor_id, actor_kind=self.human.kind,
            role=AuthorityRole.INDEPENDENT_REVIEWER,
            action=AuthorityAction.INDEPENDENT_REVIEW,
            outcome=DecisionOutcome.APPROVED, reason="Review.", decided_at=LATER,
        )
        with self.assertRaises(DomainError):
            record_authority_decision(aggregate, review, assignment)

    def test_approval_requires_matching_role_and_non_expired_assignment(self):
        aggregate = self.change()
        decision = self.approval(aggregate)
        wrong_role = self.assignment(self.reviewer, AuthorityRole.INDEPENDENT_REVIEWER)
        with self.assertRaises(DomainError):
            record_authority_decision(aggregate, decision, wrong_role)
        expired = self.assignment(
            self.reviewer, AuthorityRole.ACCEPTANCE,
            valid_until=NOW + timedelta(seconds=1),
        )
        with self.assertRaises(DomainError):
            record_authority_decision(aggregate, decision, expired)

    def test_approval_cannot_authorize_a_superseded_scope(self):
        aggregate = self.change()
        stale = self.approval(aggregate)
        aggregate = revise_scope(
            aggregate, scope_revision_id="change-1-scope-2",
            included=("aldc/core/**",), excluded=(), targets=(),
            snapshot_digest="sha256:new", reason="Scope expanded.",
            actor=self.human, at=LATER,
        )
        with self.assertRaises(DomainError):
            record_authority_decision(
                aggregate, stale, self.assignment(self.reviewer, AuthorityRole.ACCEPTANCE)
            )

    def test_delivery_change_cannot_complete_without_verification_and_approval(self):
        aggregate = self.verified_work_unit(self.change())
        with self.assertRaises(DomainError):
            complete_change(aggregate, actor=self.human, at=LATER + timedelta(minutes=3))

    def test_delivery_change_completes_after_current_verification_and_human_acceptance(self):
        aggregate = self.verified_work_unit(self.change())
        accepted_at = aggregate.events[-1].occurred_at + timedelta(minutes=1)
        aggregate = record_authority_decision(
            aggregate, self.approval(aggregate, decided_at=accepted_at),
            self.assignment(self.reviewer, AuthorityRole.ACCEPTANCE),
        )
        aggregate = complete_change(
            aggregate, actor=self.human, at=LATER + timedelta(minutes=3)
        )
        self.assertEqual(aggregate.change.lifecycle_state, ChangeState.COMPLETED)

    def test_exploratory_change_can_complete_without_a_delivery_artifact(self):
        aggregate = self.change(ChangeRegime.EXPLORATORY)
        aggregate = transition_change(
            aggregate, ChangeState.PENDING, actor=self.human, at=LATER
        )
        aggregate = transition_change(
            aggregate, ChangeState.RUNNING, actor=self.human,
            at=LATER + timedelta(minutes=1),
        )
        aggregate = complete_change(
            aggregate, actor=self.human, at=LATER + timedelta(minutes=2)
        )
        self.assertEqual(aggregate.change.lifecycle_state, ChangeState.COMPLETED)
        self.assertEqual(aggregate.artifact_references, ())
        self.assertEqual(aggregate.authority_decisions, ())

    def test_invalid_lifecycle_transition_is_rejected(self):
        with self.assertRaises(DomainError):
            transition_change(
                self.change(), ChangeState.COMPLETED, actor=self.human, at=LATER
            )

    def test_verification_executor_must_match_the_actor_recording_it(self):
        aggregate = self.change()
        artifact = self.artifact(aggregate)
        aggregate = attach_artifact(aggregate, artifact)
        aggregate = add_evidence(aggregate, self.evidence(aggregate))
        verification = self.verification(aggregate)
        with self.assertRaises(DomainError):
            record_verification(aggregate, verification, actor=self.human)

    def test_delivery_change_cannot_complete_from_planned_state(self):
        aggregate = self.change(ChangeRegime.EXPLORATORY)
        with self.assertRaises(DomainError):
            complete_change(aggregate, actor=self.human, at=LATER)

    def test_change_aggregate_rejects_non_contiguous_scope_revision_history(self):
        aggregate = self.change()
        invalid_scope = replace(
            aggregate.current_scope_revision,
            scope_revision_id="change-1-scope-3",
            sequence=3,
            previous_scope_revision_id="missing-scope-2",
        )
        invalid_change = replace(
            aggregate.change,
            current_scope_revision_id=invalid_scope.scope_revision_id,
        )
        with self.assertRaises(DomainError):
            ChangeAggregate(
                project=aggregate.project,
                change=invalid_change,
                scope_revisions=(aggregate.current_scope_revision, invalid_scope),
            )

    def test_domain_commands_append_governance_events(self):
        aggregate = add_work_unit(
            self.change(), work_unit_id="wu-1", objective="Implement",
            sub_scope=("aldc/core/**",), created_by=self.human, at=LATER,
        )
        self.assertGreaterEqual(len(aggregate.events), 2)
        self.assertEqual(aggregate.events[0].event_type, "change.created")
        self.assertEqual(aggregate.events[-1].event_type, "work_unit.created")


if __name__ == "__main__":
    unittest.main()
