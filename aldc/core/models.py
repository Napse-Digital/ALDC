"""Immutable domain records for the initial ALDC core.

These records model engineering governance. They do not authenticate actors,
persist data, execute external effects or replace a policy engine.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from .errors import DomainError


def _required_text(value: str, field_name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise DomainError(f"{field_name} must be a non-empty string")


def _aware_datetime(value: datetime, field_name: str) -> None:
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise DomainError(f"{field_name} must be a timezone-aware datetime")


def _unique_texts(values: tuple[str, ...], field_name: str) -> None:
    for value in values:
        _required_text(value, field_name)
    if len(values) != len(set(values)):
        raise DomainError(f"{field_name} must not contain duplicates")


class ActorKind(str, Enum):
    HUMAN = "human"
    AGENT = "agent"
    SYSTEM = "system"


@dataclass(frozen=True, slots=True)
class Actor:
    actor_id: str
    kind: ActorKind

    def __post_init__(self) -> None:
        _required_text(self.actor_id, "actor_id")


@dataclass(frozen=True, slots=True)
class Project:
    project_id: str
    name: str
    owner_id: str
    created_by: str
    created_at: datetime

    def __post_init__(self) -> None:
        for name in ("project_id", "name", "owner_id", "created_by"):
            _required_text(getattr(self, name), name)
        _aware_datetime(self.created_at, "created_at")


class ChangeRegime(str, Enum):
    EXPLORATORY = "exploratory"
    DELIVERY = "delivery"


class ChangeState(str, Enum):
    PLANNED = "planned"
    PENDING = "pending"
    RUNNING = "running"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass(frozen=True, slots=True)
class Change:
    change_id: str
    project_id: str
    regime: ChangeRegime
    intent: str
    created_by: str
    created_at: datetime
    current_scope_revision_id: str
    lifecycle_state: ChangeState = ChangeState.PLANNED
    derived_from: str | None = None
    targets: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for name in (
            "change_id", "project_id", "intent", "created_by",
            "current_scope_revision_id",
        ):
            _required_text(getattr(self, name), name)
        _aware_datetime(self.created_at, "created_at")
        _unique_texts(self.targets, "targets")
        if self.derived_from is not None:
            _required_text(self.derived_from, "derived_from")


@dataclass(frozen=True, slots=True)
class ScopeRevision:
    scope_revision_id: str
    change_id: str
    sequence: int
    included: tuple[str, ...]
    excluded: tuple[str, ...]
    targets: tuple[str, ...]
    created_by: str
    created_at: datetime
    reason: str
    snapshot_digest: str | None = None
    previous_scope_revision_id: str | None = None

    def __post_init__(self) -> None:
        for name in ("scope_revision_id", "change_id", "created_by", "reason"):
            _required_text(getattr(self, name), name)
        if self.sequence < 1:
            raise DomainError("scope revision sequence must be positive")
        _unique_texts(self.included, "included")
        _unique_texts(self.excluded, "excluded")
        _unique_texts(self.targets, "targets")
        _aware_datetime(self.created_at, "created_at")
        if self.snapshot_digest is not None:
            _required_text(self.snapshot_digest, "snapshot_digest")
        if self.previous_scope_revision_id is not None:
            _required_text(self.previous_scope_revision_id, "previous_scope_revision_id")


class WorkUnitState(str, Enum):
    PLANNED = "planned"
    READY = "ready"
    RUNNING = "running"
    BLOCKED = "blocked"
    EXECUTED = "executed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


@dataclass(frozen=True, slots=True)
class WorkUnit:
    work_unit_id: str
    change_id: str
    objective: str
    sub_scope: tuple[str, ...]
    created_by: str
    dependencies: tuple[str, ...] = ()
    target_ref: str | None = None
    assigned_to: str | None = None
    state: WorkUnitState = WorkUnitState.READY

    def __post_init__(self) -> None:
        for name in ("work_unit_id", "change_id", "objective", "created_by"):
            _required_text(getattr(self, name), name)
        _unique_texts(self.sub_scope, "sub_scope")
        _unique_texts(self.dependencies, "dependencies")
        if self.work_unit_id in self.dependencies:
            raise DomainError("a WorkUnit cannot depend on itself")
        if self.target_ref is not None:
            _required_text(self.target_ref, "target_ref")
        if self.assigned_to is not None:
            _required_text(self.assigned_to, "assigned_to")


class ExecutionStatus(str, Enum):
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"
    INDETERMINATE = "indeterminate"


@dataclass(frozen=True, slots=True)
class EngineeringExecution:
    execution_id: str
    change_id: str
    work_unit_id: str
    scope_revision_id: str
    attempt: int
    actor_id: str
    status: ExecutionStatus
    started_at: datetime
    finished_at: datetime | None = None
    failure_summary: str | None = None
    retry_of: str | None = None

    def __post_init__(self) -> None:
        for name in (
            "execution_id", "change_id", "work_unit_id", "scope_revision_id", "actor_id"
        ):
            _required_text(getattr(self, name), name)
        if self.attempt < 1:
            raise DomainError("execution attempt must be positive")
        _aware_datetime(self.started_at, "started_at")
        if self.finished_at is None and self.status is not ExecutionStatus.RUNNING:
            raise DomainError("terminal executions require finished_at")
        if self.finished_at is not None:
            _aware_datetime(self.finished_at, "finished_at")
            if self.finished_at < self.started_at:
                raise DomainError("finished_at cannot precede started_at")
            if self.status is ExecutionStatus.RUNNING:
                raise DomainError("running executions cannot have finished_at")
        if self.status in {ExecutionStatus.FAILED, ExecutionStatus.INDETERMINATE}:
            _required_text(self.failure_summary or "", "failure_summary")
        if self.retry_of is not None:
            _required_text(self.retry_of, "retry_of")


class ArtifactKind(str, Enum):
    ISSUE = "issue"
    BRANCH = "branch"
    COMMIT = "commit"
    TREE = "tree"
    PULL_REQUEST = "pull_request"
    FILE = "file"
    WORKFLOW_RUN = "workflow_run"
    REPORT = "report"
    BUILD = "build"
    PACKAGE = "package"
    RELEASE = "release"
    DEPLOYMENT = "deployment"
    SNAPSHOT = "snapshot"
    OTHER = "other"


class ArtifactRelation(str, Enum):
    ORIGINATES = "originates"
    IMPLEMENTS = "implements"
    EVALUATES = "evaluates"
    INTEGRATES = "integrates"
    PUBLISHES = "publishes"


@dataclass(frozen=True, slots=True)
class ArtifactReference:
    artifact_ref_id: str
    change_id: str
    kind: ArtifactKind
    provider: str
    external_id: str
    uri: str
    digest: str | None
    relation: ArtifactRelation
    scope_revision_id: str
    recorded_by: str
    recorded_at: datetime

    def __post_init__(self) -> None:
        for name in (
            "artifact_ref_id", "change_id", "provider", "external_id",
            "uri", "scope_revision_id", "recorded_by",
        ):
            _required_text(getattr(self, name), name)
        if self.digest is not None:
            _required_text(self.digest, "digest")
        _aware_datetime(self.recorded_at, "recorded_at")


class EvidenceMethod(str, Enum):
    OBSERVATION = "observation"
    ANALYSIS = "analysis"
    EXPERIMENT = "experiment"
    TEST_EXECUTION = "test_execution"
    DOCUMENTATION = "documentation"
    REVIEW = "review"


@dataclass(frozen=True, slots=True)
class Evidence:
    evidence_id: str
    change_id: str
    method: EvidenceMethod
    producer: str
    subject_ref: str
    scope_revision_id: str
    collected_at: datetime
    artifact_ref_id: str | None = None
    limitations: tuple[str, ...] = ()
    integrity_digest: str | None = None

    def __post_init__(self) -> None:
        for name in (
            "evidence_id", "change_id", "producer", "subject_ref", "scope_revision_id"
        ):
            _required_text(getattr(self, name), name)
        _unique_texts(self.limitations, "limitations")
        _aware_datetime(self.collected_at, "collected_at")
        if self.artifact_ref_id is not None:
            _required_text(self.artifact_ref_id, "artifact_ref_id")
        if self.integrity_digest is not None:
            _required_text(self.integrity_digest, "integrity_digest")


class VerificationOutcome(str, Enum):
    SATISFIED = "satisfied"
    INSUFFICIENT = "insufficient"
    FAILED = "failed"
    INCONCLUSIVE = "inconclusive"


@dataclass(frozen=True, slots=True)
class Verification:
    verification_id: str
    change_id: str
    scope_revision_id: str
    claim: str
    criteria: str
    method: str
    executor_id: str
    outcome: VerificationOutcome
    evidence_ids: tuple[str, ...]
    created_at: datetime
    work_unit_id: str | None = None

    def __post_init__(self) -> None:
        for name in (
            "verification_id", "change_id", "scope_revision_id", "claim",
            "criteria", "method", "executor_id",
        ):
            _required_text(getattr(self, name), name)
        _unique_texts(self.evidence_ids, "evidence_ids")
        _aware_datetime(self.created_at, "created_at")
        if self.work_unit_id is not None:
            _required_text(self.work_unit_id, "work_unit_id")
        if self.outcome is VerificationOutcome.SATISFIED and not self.evidence_ids:
            raise DomainError("a satisfied Verification requires evidence")


class AuthorityRole(str, Enum):
    INDEPENDENT_REVIEWER = "independent_reviewer"
    ACCEPTANCE = "acceptance"
    INTEGRATION = "integration"
    RELEASE = "release"
    WAIVER = "waiver"


class AuthorityAction(str, Enum):
    INDEPENDENT_REVIEW = "independent_review"
    ACCEPT_CHANGE = "accept_change"
    AUTHORIZE_INTEGRATION = "authorize_integration"
    AUTHORIZE_RELEASE = "authorize_release"
    GRANT_WAIVER = "grant_waiver"


class DecisionOutcome(str, Enum):
    APPROVED = "approved"
    REJECTED = "rejected"
    REQUEST_CHANGES = "request_changes"


@dataclass(frozen=True, slots=True)
class RoleAssignment:
    assignment_id: str
    project_id: str
    actor_id: str
    role: AuthorityRole
    granted_by: str
    valid_from: datetime
    valid_until: datetime | None = None

    def __post_init__(self) -> None:
        for name in ("assignment_id", "project_id", "actor_id", "granted_by"):
            _required_text(getattr(self, name), name)
        _aware_datetime(self.valid_from, "valid_from")
        if self.valid_until is not None:
            _aware_datetime(self.valid_until, "valid_until")
            if self.valid_until < self.valid_from:
                raise DomainError("valid_until cannot precede valid_from")


@dataclass(frozen=True, slots=True)
class AuthorityDecision:
    decision_id: str
    project_id: str
    change_id: str
    scope_revision_id: str
    actor_id: str
    actor_kind: ActorKind
    role: AuthorityRole
    action: AuthorityAction
    outcome: DecisionOutcome
    reason: str
    decided_at: datetime

    def __post_init__(self) -> None:
        for name in (
            "decision_id", "project_id", "change_id", "scope_revision_id",
            "actor_id", "reason",
        ):
            _required_text(getattr(self, name), name)
        _aware_datetime(self.decided_at, "decided_at")


@dataclass(frozen=True, slots=True)
class Approval(AuthorityDecision):
    """A typed authority decision used for a review or approval action."""


@dataclass(frozen=True, slots=True)
class GovernanceEvent:
    event_id: str
    event_type: str
    change_id: str
    actor_id: str
    subject_ref: str
    occurred_at: datetime
    payload: tuple[tuple[str, str], ...] = ()

    def __post_init__(self) -> None:
        for name in ("event_id", "event_type", "change_id", "actor_id", "subject_ref"):
            _required_text(getattr(self, name), name)
        _aware_datetime(self.occurred_at, "occurred_at")


@dataclass(frozen=True, slots=True)
class ChangeAggregate:
    project: Project
    change: Change
    scope_revisions: tuple[ScopeRevision, ...]
    work_units: tuple[WorkUnit, ...] = ()
    executions: tuple[EngineeringExecution, ...] = ()
    artifact_references: tuple[ArtifactReference, ...] = ()
    evidence: tuple[Evidence, ...] = ()
    verifications: tuple[Verification, ...] = ()
    authority_decisions: tuple[AuthorityDecision, ...] = ()
    events: tuple[GovernanceEvent, ...] = ()

    def __post_init__(self) -> None:
        if self.project.project_id != self.change.project_id:
            raise DomainError("aggregate Project does not own the Change")
        if not self.scope_revisions:
            raise DomainError("a Change must have at least one ScopeRevision")
        if any(item.change_id != self.change.change_id for item in self.scope_revisions):
            raise DomainError("ScopeRevision belongs to another Change")
        if self.change.current_scope_revision_id != self.scope_revisions[-1].scope_revision_id:
            raise DomainError("current ScopeRevision must be the last appended revision")
        for index, revision in enumerate(self.scope_revisions, start=1):
            if revision.sequence != index:
                raise DomainError("ScopeRevision sequence must be contiguous and start at 1")
            expected_previous = (
                None if index == 1 else self.scope_revisions[index - 2].scope_revision_id
            )
            if revision.previous_scope_revision_id != expected_previous:
                raise DomainError("ScopeRevision history must form a contiguous predecessor chain")
        if self.change.targets != self.scope_revisions[-1].targets:
            raise DomainError("Change targets must match the current ScopeRevision")
        self._assert_unique("scope_revisions", (item.scope_revision_id for item in self.scope_revisions))
        self._assert_unique("work_units", (item.work_unit_id for item in self.work_units))
        self._assert_unique("executions", (item.execution_id for item in self.executions))
        self._assert_unique("artifact_references", (item.artifact_ref_id for item in self.artifact_references))
        self._assert_unique("evidence", (item.evidence_id for item in self.evidence))
        self._assert_unique("verifications", (item.verification_id for item in self.verifications))
        self._assert_unique("authority_decisions", (item.decision_id for item in self.authority_decisions))

    @staticmethod
    def _assert_unique(collection_name: str, values) -> None:
        values = tuple(values)
        if len(values) != len(set(values)):
            raise DomainError(f"{collection_name} identifiers must be unique")

    @property
    def current_scope_revision(self) -> ScopeRevision:
        return self.scope_revisions[-1]

    @property
    def authors(self) -> frozenset[str]:
        values = {self.change.created_by}
        values.update(item.created_by for item in self.work_units)
        values.update(item.assigned_to for item in self.work_units if item.assigned_to)
        values.update(item.actor_id for item in self.executions)
        return frozenset(values)
