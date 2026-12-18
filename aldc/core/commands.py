"""Pure commands for the immutable ALDC Change aggregate."""

from __future__ import annotations

from dataclasses import replace
from uuid import uuid4

from .errors import DomainError
from .models import (
    Actor,
    ActorKind,
    ArtifactReference,
    AuthorityAction,
    AuthorityDecision,
    AuthorityRole,
    Change,
    ChangeAggregate,
    ChangeRegime,
    ChangeState,
    DecisionOutcome,
    EngineeringExecution,
    ExecutionStatus,
    Evidence,
    GovernanceEvent,
    Project,
    RoleAssignment,
    ScopeRevision,
    Verification,
    VerificationOutcome,
    WorkUnit,
    WorkUnitState,
)


TERMINAL_CHANGE_STATES = {
    ChangeState.COMPLETED,
    ChangeState.FAILED,
    ChangeState.CANCELLED,
}

_ALLOWED_TRANSITIONS = {
    ChangeState.PLANNED: {ChangeState.PENDING, ChangeState.BLOCKED, ChangeState.CANCELLED},
    ChangeState.PENDING: {ChangeState.RUNNING, ChangeState.BLOCKED, ChangeState.CANCELLED},
    ChangeState.RUNNING: {
        ChangeState.PENDING, ChangeState.BLOCKED, ChangeState.FAILED, ChangeState.CANCELLED
    },
    ChangeState.BLOCKED: {ChangeState.PENDING, ChangeState.RUNNING, ChangeState.CANCELLED},
}

_ACTION_ROLE = {
    AuthorityAction.INDEPENDENT_REVIEW: AuthorityRole.INDEPENDENT_REVIEWER,
    AuthorityAction.ACCEPT_CHANGE: AuthorityRole.ACCEPTANCE,
    AuthorityAction.AUTHORIZE_INTEGRATION: AuthorityRole.INTEGRATION,
    AuthorityAction.AUTHORIZE_RELEASE: AuthorityRole.RELEASE,
    AuthorityAction.GRANT_WAIVER: AuthorityRole.WAIVER,
}


def _ensure_open(aggregate: ChangeAggregate) -> None:
    if aggregate.change.lifecycle_state in TERMINAL_CHANGE_STATES:
        raise DomainError("terminal Changes cannot be modified")


def _event(
    aggregate: ChangeAggregate,
    event_type: str,
    actor_id: str,
    subject_ref: str,
    at,
    payload: tuple[tuple[str, str], ...] = (),
) -> ChangeAggregate:
    event = GovernanceEvent(
        event_id=f"{aggregate.change.change_id}:event:{len(aggregate.events) + 1}",
        event_type=event_type,
        change_id=aggregate.change.change_id,
        actor_id=actor_id,
        subject_ref=subject_ref,
        occurred_at=at,
        payload=payload,
    )
    return replace(aggregate, events=aggregate.events + (event,))


def create_project(
    *,
    project_id: str,
    name: str,
    owner_id: str,
    created_by: Actor,
    at,
) -> Project:
    return Project(
        project_id=project_id,
        name=name,
        owner_id=owner_id,
        created_by=created_by.actor_id,
        created_at=at,
    )


def create_change(
    project: Project,
    *,
    change_id: str,
    regime: ChangeRegime,
    intent: str,
    created_by: Actor,
    scope_revision_id: str,
    included: tuple[str, ...],
    excluded: tuple[str, ...],
    targets: tuple[str, ...],
    at,
    derived_from: str | None = None,
) -> ChangeAggregate:
    change = Change(
        change_id=change_id,
        project_id=project.project_id,
        regime=regime,
        intent=intent,
        created_by=created_by.actor_id,
        created_at=at,
        current_scope_revision_id=scope_revision_id,
        derived_from=derived_from,
        targets=targets,
    )
    scope = ScopeRevision(
        scope_revision_id=scope_revision_id,
        change_id=change_id,
        sequence=1,
        included=included,
        excluded=excluded,
        targets=targets,
        created_by=created_by.actor_id,
        created_at=at,
        reason="Initial Change scope.",
    )
    aggregate = ChangeAggregate(project=project, change=change, scope_revisions=(scope,))
    aggregate = _event(
        aggregate, "change.created", created_by.actor_id, change_id, at,
        (("regime", regime.value),),
    )
    return _event(
        aggregate, "scope_revision.created", created_by.actor_id, scope_revision_id, at,
        (("sequence", "1"),),
    )


def promote_exploratory_change(
    source: ChangeAggregate,
    *,
    change_id: str,
    scope_revision_id: str,
    intent: str,
    created_by: Actor,
    at,
) -> ChangeAggregate:
    if source.change.regime is not ChangeRegime.EXPLORATORY:
        raise DomainError("only an exploratory Change can be promoted")
    if source.change.lifecycle_state is not ChangeState.COMPLETED:
        raise DomainError("exploratory Change must be completed before promotion")
    scope = source.current_scope_revision
    return create_change(
        source.project,
        change_id=change_id,
        regime=ChangeRegime.DELIVERY,
        intent=intent,
        created_by=created_by,
        scope_revision_id=scope_revision_id,
        included=scope.included,
        excluded=scope.excluded,
        targets=scope.targets,
        at=at,
        derived_from=source.change.change_id,
    )


def transition_change(
    aggregate: ChangeAggregate,
    target_state: ChangeState,
    *,
    actor: Actor,
    at,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    current = aggregate.change.lifecycle_state
    if target_state is ChangeState.COMPLETED:
        raise DomainError("use complete_change so completion preconditions are verified")
    if target_state not in _ALLOWED_TRANSITIONS.get(current, set()):
        raise DomainError(f"transition {current.value} -> {target_state.value} is not allowed")
    change = replace(aggregate.change, lifecycle_state=target_state)
    updated = replace(aggregate, change=change)
    return _event(
        updated, "change.state_changed", actor.actor_id, change.change_id, at,
        (("from", current.value), ("to", target_state.value)),
    )


def revise_scope(
    aggregate: ChangeAggregate,
    *,
    scope_revision_id: str,
    included: tuple[str, ...],
    excluded: tuple[str, ...],
    targets: tuple[str, ...],
    snapshot_digest: str | None,
    reason: str,
    actor: Actor,
    at,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if any(item.status is ExecutionStatus.RUNNING for item in aggregate.executions):
        raise DomainError("Scope cannot change while an EngineeringExecution is running")
    if any(item.scope_revision_id == scope_revision_id for item in aggregate.scope_revisions):
        raise DomainError("ScopeRevision identifier already exists")
    previous = aggregate.current_scope_revision
    revision = ScopeRevision(
        scope_revision_id=scope_revision_id,
        change_id=aggregate.change.change_id,
        sequence=previous.sequence + 1,
        included=included,
        excluded=excluded,
        targets=targets,
        created_by=actor.actor_id,
        created_at=at,
        reason=reason,
        snapshot_digest=snapshot_digest,
        previous_scope_revision_id=previous.scope_revision_id,
    )
    change = replace(
        aggregate.change,
        current_scope_revision_id=revision.scope_revision_id,
        targets=targets,
    )
    invalidated_work_unit_ids = {
        item.work_unit_id
        for item in aggregate.work_units
        if item.state in {WorkUnitState.EXECUTED, WorkUnitState.COMPLETED}
    }
    work_units_by_id = _work_unit_map(aggregate)
    reopened_work_units = []
    for item in aggregate.work_units:
        if item.work_unit_id not in invalidated_work_unit_ids:
            reopened_work_units.append(item)
            continue
        dependencies_remain_complete = all(
            dependency not in invalidated_work_unit_ids
            and work_units_by_id[dependency].state is WorkUnitState.COMPLETED
            for dependency in item.dependencies
        )
        reopened_work_units.append(
            replace(
                item,
                state=(
                    WorkUnitState.READY
                    if dependencies_remain_complete
                    else WorkUnitState.PLANNED
                ),
            )
        )
    updated = replace(
        aggregate,
        change=change,
        scope_revisions=aggregate.scope_revisions + (revision,),
        work_units=tuple(reopened_work_units),
    )
    updated = _event(
        updated, "scope_revision.created", actor.actor_id, revision.scope_revision_id, at,
        (("sequence", str(revision.sequence)), ("previous", previous.scope_revision_id)),
    )
    for work_unit_id in sorted(invalidated_work_unit_ids):
        updated = _event(
            updated,
            "work_unit.reopened_by_scope_revision",
            actor.actor_id,
            work_unit_id,
            at,
            (("scope_revision_id", revision.scope_revision_id),),
        )
    return updated


def _work_unit_map(aggregate: ChangeAggregate) -> dict[str, WorkUnit]:
    return {item.work_unit_id: item for item in aggregate.work_units}


def _assert_acyclic(graph: dict[str, tuple[str, ...]]) -> None:
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            raise DomainError("WorkUnit dependencies must form an acyclic graph")
        if node in visited:
            return
        visiting.add(node)
        for dependency in graph.get(node, ()):
            if dependency not in graph:
                raise DomainError(f"unknown WorkUnit dependency: {dependency}")
            visit(dependency)
        visiting.remove(node)
        visited.add(node)

    for node in graph:
        visit(node)


def add_work_unit(
    aggregate: ChangeAggregate,
    *,
    work_unit_id: str,
    objective: str,
    sub_scope: tuple[str, ...],
    created_by: Actor,
    at,
    dependencies: tuple[str, ...] = (),
    target_ref: str | None = None,
    assigned_to: str | None = None,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if any(item.work_unit_id == work_unit_id for item in aggregate.work_units):
        raise DomainError("WorkUnit identifier already exists")
    existing = _work_unit_map(aggregate)
    if any(dep not in existing for dep in dependencies):
        raise DomainError("WorkUnit dependencies must reference existing WorkUnits")
    graph = {key: item.dependencies for key, item in existing.items()}
    graph[work_unit_id] = dependencies
    _assert_acyclic(graph)
    dependencies_complete = all(
        existing[dep].state is WorkUnitState.COMPLETED for dep in dependencies
    )
    unit = WorkUnit(
        work_unit_id=work_unit_id,
        change_id=aggregate.change.change_id,
        objective=objective,
        sub_scope=sub_scope,
        created_by=created_by.actor_id,
        dependencies=dependencies,
        target_ref=target_ref,
        assigned_to=assigned_to,
        state=WorkUnitState.READY if dependencies_complete else WorkUnitState.PLANNED,
    )
    updated = replace(aggregate, work_units=aggregate.work_units + (unit,))
    return _event(updated, "work_unit.created", created_by.actor_id, work_unit_id, at)


def set_work_unit_dependencies(
    aggregate: ChangeAggregate,
    *,
    work_unit_id: str,
    dependencies: tuple[str, ...],
    actor: Actor,
    at,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    existing = _work_unit_map(aggregate)
    if work_unit_id not in existing:
        raise DomainError("WorkUnit not found")
    unit = existing[work_unit_id]
    if unit.state in {WorkUnitState.RUNNING, WorkUnitState.EXECUTED, WorkUnitState.COMPLETED}:
        raise DomainError("dependencies cannot change after execution starts")
    if any(dep not in existing for dep in dependencies):
        raise DomainError("WorkUnit dependencies must reference existing WorkUnits")
    graph = {key: item.dependencies for key, item in existing.items()}
    graph[work_unit_id] = dependencies
    _assert_acyclic(graph)
    ready = all(existing[dep].state is WorkUnitState.COMPLETED for dep in dependencies)
    new_unit = replace(
        unit, dependencies=dependencies,
        state=WorkUnitState.READY if ready else WorkUnitState.PLANNED,
    )
    updated = replace(
        aggregate,
        work_units=tuple(new_unit if item.work_unit_id == work_unit_id else item
                         for item in aggregate.work_units),
    )
    return _event(updated, "work_unit.dependencies_changed", actor.actor_id, work_unit_id, at)


def start_execution(
    aggregate: ChangeAggregate,
    *,
    work_unit_id: str,
    execution_id: str,
    actor: Actor,
    at,
    retry_of: str | None = None,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if aggregate.change.lifecycle_state is not ChangeState.RUNNING:
        raise DomainError("Change must be running before a WorkUnit can execute")
    units = _work_unit_map(aggregate)
    unit = units.get(work_unit_id)
    if unit is None:
        raise DomainError("WorkUnit not found")
    if unit.state not in {WorkUnitState.READY, WorkUnitState.BLOCKED}:
        raise DomainError("WorkUnit is not ready for execution")
    if any(units[dep].state is not WorkUnitState.COMPLETED for dep in unit.dependencies):
        raise DomainError("WorkUnit prerequisites are not completed")
    attempts = sorted(
        (item for item in aggregate.executions if item.work_unit_id == work_unit_id),
        key=lambda item: item.attempt,
    )
    if any(item.status is ExecutionStatus.RUNNING for item in attempts):
        raise DomainError("WorkUnit already has a running execution")
    last = attempts[-1] if attempts else None
    if last is None:
        if retry_of is not None:
            raise DomainError("first execution cannot retry a prior attempt")
    elif last.status in {ExecutionStatus.FAILED, ExecutionStatus.INDETERMINATE}:
        if retry_of != last.execution_id:
            raise DomainError("retry must reference the latest failed/indeterminate attempt")
    elif retry_of is not None:
        raise DomainError("retry_of is valid only after a failed/indeterminate attempt")
    execution = EngineeringExecution(
        execution_id=execution_id,
        change_id=aggregate.change.change_id,
        work_unit_id=work_unit_id,
        scope_revision_id=aggregate.change.current_scope_revision_id,
        attempt=(last.attempt + 1) if last else 1,
        actor_id=actor.actor_id,
        status=ExecutionStatus.RUNNING,
        started_at=at,
        retry_of=retry_of,
    )
    new_unit = replace(unit, state=WorkUnitState.RUNNING)
    updated = replace(
        aggregate,
        work_units=tuple(new_unit if item.work_unit_id == work_unit_id else item
                         for item in aggregate.work_units),
        executions=aggregate.executions + (execution,),
    )
    return _event(updated, "execution.started", actor.actor_id, execution_id, at)


def finish_execution(
    aggregate: ChangeAggregate,
    *,
    execution_id: str,
    actor: Actor,
    outcome: ExecutionStatus,
    at,
    failure_summary: str | None = None,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    execution = next(
        (item for item in aggregate.executions if item.execution_id == execution_id), None
    )
    if execution is None:
        raise DomainError("EngineeringExecution not found")
    if execution.status is not ExecutionStatus.RUNNING:
        raise DomainError("only a running execution can be finished")
    if outcome is ExecutionStatus.RUNNING:
        raise DomainError("finish_execution requires a terminal outcome")
    finished = replace(
        execution, status=outcome, finished_at=at, failure_summary=failure_summary
    )
    new_units = []
    for item in aggregate.work_units:
        if item.work_unit_id != execution.work_unit_id:
            new_units.append(item)
        elif outcome is ExecutionStatus.SUCCEEDED:
            new_units.append(replace(item, state=WorkUnitState.EXECUTED))
        elif outcome in {ExecutionStatus.FAILED, ExecutionStatus.INDETERMINATE}:
            new_units.append(replace(item, state=WorkUnitState.BLOCKED))
        else:
            new_units.append(replace(item, state=WorkUnitState.READY))
    updated = replace(
        aggregate,
        executions=tuple(finished if item.execution_id == execution_id else item
                         for item in aggregate.executions),
        work_units=tuple(new_units),
    )
    return _event(updated, "execution.finished", actor.actor_id, execution_id, at,
                  (("outcome", outcome.value),))


def attach_artifact(
    aggregate: ChangeAggregate,
    artifact: ArtifactReference,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if artifact.change_id != aggregate.change.change_id:
        raise DomainError("ArtifactReference belongs to another Change")
    if artifact.scope_revision_id != aggregate.change.current_scope_revision_id:
        raise DomainError("ArtifactReference must identify the current ScopeRevision")
    if any(item.artifact_ref_id == artifact.artifact_ref_id for item in aggregate.artifact_references):
        raise DomainError("ArtifactReference identifier already exists")
    if artifact.recorded_by == "":
        raise DomainError("ArtifactReference requires a producer")
    updated = replace(
        aggregate, artifact_references=aggregate.artifact_references + (artifact,)
    )
    return _event(
        updated, "artifact_reference.attached", artifact.recorded_by,
        artifact.artifact_ref_id, artifact.recorded_at,
    )


def add_evidence(
    aggregate: ChangeAggregate,
    evidence: Evidence,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if evidence.change_id != aggregate.change.change_id:
        raise DomainError("Evidence belongs to another Change")
    if evidence.scope_revision_id != aggregate.change.current_scope_revision_id:
        raise DomainError("Evidence must identify the current ScopeRevision")
    if evidence.artifact_ref_id is not None:
        artifact = next(
            (item for item in aggregate.artifact_references
             if item.artifact_ref_id == evidence.artifact_ref_id), None
        )
        if artifact is None:
            raise DomainError("Evidence references an unattached ArtifactReference")
        if artifact.change_id != evidence.change_id:
            raise DomainError("Evidence and ArtifactReference must share a Change")
        if artifact.scope_revision_id != evidence.scope_revision_id:
            raise DomainError("Evidence and ArtifactReference must share a ScopeRevision")
    if any(item.evidence_id == evidence.evidence_id for item in aggregate.evidence):
        raise DomainError("Evidence identifier already exists")
    updated = replace(aggregate, evidence=aggregate.evidence + (evidence,))
    return _event(
        updated, "evidence.recorded", evidence.producer, evidence.evidence_id,
        evidence.collected_at,
    )


def record_verification(
    aggregate: ChangeAggregate,
    verification: Verification,
    *,
    actor: Actor,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if verification.change_id != aggregate.change.change_id:
        raise DomainError("Verification belongs to another Change")
    if verification.scope_revision_id != aggregate.change.current_scope_revision_id:
        raise DomainError("Verification must identify the current ScopeRevision")
    if verification.executor_id != actor.actor_id:
        raise DomainError("Verification executor must match the Actor recording it")
    if verification.work_unit_id is not None:
        unit = next(
            (item for item in aggregate.work_units
             if item.work_unit_id == verification.work_unit_id), None
        )
        if unit is None:
            raise DomainError("Verification references an unknown WorkUnit")
        if unit.state not in {WorkUnitState.EXECUTED, WorkUnitState.COMPLETED}:
            raise DomainError("WorkUnit must have a successful execution before verification")
    evidence_by_id = {item.evidence_id: item for item in aggregate.evidence}
    for evidence_id in verification.evidence_ids:
        evidence = evidence_by_id.get(evidence_id)
        if evidence is None:
            raise DomainError(f"Verification references unknown Evidence: {evidence_id}")
        if evidence.change_id != verification.change_id:
            raise DomainError("Verification Evidence belongs to another Change")
        if evidence.scope_revision_id != verification.scope_revision_id:
            raise DomainError("Verification Evidence belongs to another ScopeRevision")
    if any(item.verification_id == verification.verification_id for item in aggregate.verifications):
        raise DomainError("Verification identifier already exists")
    updated = replace(aggregate, verifications=aggregate.verifications + (verification,))
    return _event(
        updated, "verification.recorded", actor.actor_id,
        verification.verification_id, verification.created_at,
        (("outcome", verification.outcome.value),),
    )


def is_verification_current(
    aggregate: ChangeAggregate,
    verification_id: str,
) -> bool:
    verification = next(
        (item for item in aggregate.verifications
         if item.verification_id == verification_id), None
    )
    return bool(
        verification
        and verification.scope_revision_id == aggregate.change.current_scope_revision_id
    )


def complete_work_unit(
    aggregate: ChangeAggregate,
    *,
    work_unit_id: str,
    actor: Actor,
    at,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    unit = next(
        (item for item in aggregate.work_units if item.work_unit_id == work_unit_id), None
    )
    if unit is None:
        raise DomainError("WorkUnit not found")
    if unit.state is not WorkUnitState.EXECUTED:
        raise DomainError("WorkUnit requires a successful execution before completion")
    current_verifications = [
        item for item in aggregate.verifications
        if item.work_unit_id == work_unit_id
        and item.scope_revision_id == aggregate.change.current_scope_revision_id
        and item.outcome is VerificationOutcome.SATISFIED
    ]
    if not current_verifications:
        raise DomainError("WorkUnit requires a current satisfactory Verification")
    new_units = []
    for item in aggregate.work_units:
        if item.work_unit_id == work_unit_id:
            new_units.append(replace(item, state=WorkUnitState.COMPLETED))
        elif (
            item.state is WorkUnitState.PLANNED
            and all(
                next(
                    dep for dep in aggregate.work_units
                    if dep.work_unit_id == dependency
                ).state is WorkUnitState.COMPLETED
                for dependency in item.dependencies
            )
        ):
            new_units.append(replace(item, state=WorkUnitState.READY))
        else:
            new_units.append(item)
    updated = replace(aggregate, work_units=tuple(new_units))
    return _event(updated, "work_unit.completed", actor.actor_id, work_unit_id, at)


def record_authority_decision(
    aggregate: ChangeAggregate,
    decision: AuthorityDecision,
    assignment: RoleAssignment,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if decision.project_id != aggregate.project.project_id:
        raise DomainError("AuthorityDecision belongs to another Project")
    if decision.change_id != aggregate.change.change_id:
        raise DomainError("AuthorityDecision belongs to another Change")
    if decision.scope_revision_id != aggregate.change.current_scope_revision_id:
        raise DomainError("AuthorityDecision must identify the current ScopeRevision")
    if decision.actor_kind is not ActorKind.HUMAN:
        raise DomainError("only a human actor may issue an Approval/AuthorityDecision")
    required_role = _ACTION_ROLE[decision.action]
    if assignment.project_id != aggregate.project.project_id:
        raise DomainError("RoleAssignment belongs to another Project")
    if assignment.actor_id != decision.actor_id or assignment.role is not required_role:
        raise DomainError("RoleAssignment does not authorize this actor/action")
    if decision.decided_at < assignment.valid_from:
        raise DomainError("RoleAssignment was not yet valid at decision time")
    if assignment.valid_until is not None and decision.decided_at > assignment.valid_until:
        raise DomainError("RoleAssignment expired before decision time")
    if (
        decision.action is AuthorityAction.INDEPENDENT_REVIEW
        and decision.actor_id in aggregate.authors
    ):
        raise DomainError("an independent reviewer cannot be an author of the Change")
    if any(item.decision_id == decision.decision_id for item in aggregate.authority_decisions):
        raise DomainError("AuthorityDecision identifier already exists")
    updated = replace(
        aggregate, authority_decisions=aggregate.authority_decisions + (decision,)
    )
    return _event(
        updated, "authority.decision_recorded", decision.actor_id,
        decision.decision_id, decision.decided_at,
        (("action", decision.action.value), ("outcome", decision.outcome.value)),
    )


def complete_change(
    aggregate: ChangeAggregate,
    *,
    actor: Actor,
    at,
) -> ChangeAggregate:
    _ensure_open(aggregate)
    if aggregate.change.lifecycle_state is not ChangeState.RUNNING:
        raise DomainError("Change must be running before it can be completed")
    unfinished = [
        item.work_unit_id for item in aggregate.work_units
        if item.state not in {WorkUnitState.COMPLETED, WorkUnitState.CANCELLED}
    ]
    if unfinished:
        raise DomainError("Change cannot complete while WorkUnits remain unfinished")
    if aggregate.change.regime is ChangeRegime.DELIVERY:
        current_verifications = [
            item for item in aggregate.verifications
            if item.scope_revision_id == aggregate.change.current_scope_revision_id
            and item.outcome is VerificationOutcome.SATISFIED
        ]
        if not current_verifications:
            raise DomainError("Delivery Change requires current satisfactory Verification")
        if not any(
            item.scope_revision_id == aggregate.change.current_scope_revision_id
            and item.relation.value in {"implements", "integrates", "publishes"}
            for item in aggregate.artifact_references
        ):
            raise DomainError("Delivery Change requires a current implementation artifact")
        if not any(
            item.scope_revision_id == aggregate.change.current_scope_revision_id
            and item.action is AuthorityAction.ACCEPT_CHANGE
            and item.outcome is DecisionOutcome.APPROVED
            and item.actor_kind is ActorKind.HUMAN
            for item in aggregate.authority_decisions
        ):
            raise DomainError("Delivery Change requires an accepted human decision")
    change = replace(aggregate.change, lifecycle_state=ChangeState.COMPLETED)
    updated = replace(aggregate, change=change)
    return _event(updated, "change.completed", actor.actor_id, change.change_id, at)
