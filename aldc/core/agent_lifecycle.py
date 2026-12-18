"""Project-scoped agent registration, version approval and transition control.

ALDC stores one current approved Git version pointer and the currently active
transition. Git remains the durable history for prior specifications; NAF owns
technical identity and runtime execution control.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, replace
from datetime import datetime
from enum import Enum

from .errors import DomainError
from .models import Actor, ActorKind, Project, _aware_datetime, _required_text


_SHA40 = re.compile(r"^[0-9a-f]{40}$")
_SHA256 = re.compile(r"^sha256:[0-9a-f]{64}$")


class AgentTransitionReason(str, Enum):
    UPDATE = "update"
    ROLLBACK = "rollback"


class AgentTransitionStatus(str, Enum):
    INTERRUPTING = "interrupting"
    QUIESCED = "quiesced"
    APPROVED = "approved"


@dataclass(frozen=True, slots=True)
class AgentVersionReference:
    """Immutable pointer to an agent specification stored in GitHub."""

    specification_version: str
    version_ref: str
    repository: str
    commit_sha: str
    specification_path: str
    specification_digest: str

    def __post_init__(self) -> None:
        for field in ("specification_version", "version_ref", "repository", "specification_path"):
            _required_text(getattr(self, field), field)
        if not _SHA40.fullmatch(self.commit_sha):
            raise DomainError("commit_sha must be a full immutable 40-character Git SHA")
        if not _SHA256.fullmatch(self.specification_digest):
            raise DomainError("specification_digest must be a sha256 digest")
        expected_ref = f"github:{self.repository}@{self.commit_sha}"
        if self.version_ref != expected_ref:
            raise DomainError("version_ref must identify the exact repository and commit")
        if self.specification_path.startswith("/") or ".." in self.specification_path.split("/"):
            raise DomainError("specification_path must be a repository-relative path")


@dataclass(frozen=True, slots=True)
class AgentExecutionCheckpointReference:
    """ALDC-safe metadata reference to a NAF-owned durable execution checkpoint."""

    checkpoint_ref: str
    execution_ref: str
    agent_id: str
    tenant_ref: str
    specification_version: str
    specification_version_ref: str
    checkpoint_format: str
    checkpoint_digest: str
    unresolved_effect_refs: tuple[str, ...]
    created_at: datetime
    interrupted_at: datetime

    def __post_init__(self) -> None:
        for field in (
            "checkpoint_ref", "execution_ref", "agent_id", "tenant_ref",
            "specification_version", "specification_version_ref", "checkpoint_format",
        ):
            _required_text(getattr(self, field), field)
        if not _SHA256.fullmatch(self.checkpoint_digest):
            raise DomainError("checkpoint_digest must be a lowercase SHA-256 digest")
        if not isinstance(self.unresolved_effect_refs, (tuple, list)):
            raise DomainError("unresolved_effect_refs must be a sequence")
        unresolved = tuple(self.unresolved_effect_refs)
        for ref in unresolved:
            _required_text(ref, "unresolved_effect_refs")
        if len(unresolved) != len(set(unresolved)):
            raise DomainError("unresolved_effect_refs must not contain duplicates")
        object.__setattr__(self, "unresolved_effect_refs", unresolved)
        _aware_datetime(self.created_at, "created_at")
        _aware_datetime(self.interrupted_at, "interrupted_at")


@dataclass(frozen=True, slots=True)
class AgentQuiescenceReceipt:
    """Validated NAF evidence that one exact agent version is fully quiescent."""

    agent_id: str
    tenant_ref: str
    source_specification_version: str
    source_version_ref: str
    transition_id: str
    admission_closed: bool
    observed_running_execution_count: int
    running_execution_count: int
    checkpoints: tuple[AgentExecutionCheckpointReference, ...]
    completed_at: datetime

    def __post_init__(self) -> None:
        for field in (
            "agent_id", "tenant_ref", "source_specification_version",
            "source_version_ref", "transition_id",
        ):
            _required_text(getattr(self, field), field)
        if self.admission_closed is not True:
            raise DomainError("quiescence requires closed execution admission")
        for field in ("observed_running_execution_count", "running_execution_count"):
            value = getattr(self, field)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise DomainError(f"{field} must be a non-negative integer")
        if self.running_execution_count != 0:
            raise DomainError("quiescence cannot be recorded while executions are still running")
        if not isinstance(self.checkpoints, (tuple, list)):
            raise DomainError("checkpoints must be a sequence")
        checkpoints = tuple(self.checkpoints)
        if len(checkpoints) != self.observed_running_execution_count:
            raise DomainError("every observed running execution requires exactly one checkpoint")
        execution_refs: set[str] = set()
        checkpoint_refs: set[str] = set()
        for checkpoint in checkpoints:
            if not isinstance(checkpoint, AgentExecutionCheckpointReference):
                raise DomainError("checkpoints must contain AgentExecutionCheckpointReference values")
            if (
                checkpoint.agent_id != self.agent_id
                or checkpoint.tenant_ref != self.tenant_ref
                or checkpoint.specification_version != self.source_specification_version
                or checkpoint.specification_version_ref != self.source_version_ref
            ):
                raise DomainError("checkpoint is outside the quiescence receipt scope")
            if checkpoint.execution_ref in execution_refs:
                raise DomainError("a running execution may appear only once in a quiescence receipt")
            if checkpoint.checkpoint_ref in checkpoint_refs:
                raise DomainError("checkpoint references must be unique in a quiescence receipt")
            execution_refs.add(checkpoint.execution_ref)
            checkpoint_refs.add(checkpoint.checkpoint_ref)
        object.__setattr__(self, "checkpoints", checkpoints)
        _aware_datetime(self.completed_at, "completed_at")
        if any(
            checkpoint.created_at > self.completed_at
            or checkpoint.interrupted_at > self.completed_at
            for checkpoint in checkpoints
        ):
            raise DomainError("checkpoint creation cannot occur after quiescence completion")


@dataclass(frozen=True, slots=True)
class AgentExecutionInterruptionRecord:
    """Lifecycle attribution plus the opaque NAF checkpoint descriptor."""

    checkpoint: AgentExecutionCheckpointReference
    reason: AgentTransitionReason
    transition_id: str
    resumed_at: datetime | None = None
    resumed_by_transition_id: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.checkpoint, AgentExecutionCheckpointReference):
            raise DomainError("checkpoint must be an AgentExecutionCheckpointReference")
        if not isinstance(self.reason, AgentTransitionReason):
            raise DomainError("reason must be an AgentTransitionReason")
        _required_text(self.transition_id, "transition_id")
        if self.resumed_at is None:
            if self.resumed_by_transition_id is not None:
                raise DomainError("resumed_by_transition_id requires resumed_at")
        else:
            _aware_datetime(self.resumed_at, "resumed_at")
            if self.resumed_at < self.checkpoint.created_at:
                raise DomainError("resumed_at cannot precede checkpoint creation")
            _required_text(self.resumed_by_transition_id or "", "resumed_by_transition_id")

    @property
    def agent_id(self) -> str:
        return self.checkpoint.agent_id

    @property
    def execution_ref(self) -> str:
        return self.checkpoint.execution_ref

    @property
    def checkpoint_ref(self) -> str:
        return self.checkpoint.checkpoint_ref

    @property
    def source_version_ref(self) -> str:
        return self.checkpoint.specification_version_ref

    @property
    def interrupted_at(self) -> datetime:
        return self.checkpoint.interrupted_at


@dataclass(frozen=True, slots=True)
class AgentExecutionResumeReceipt:
    """NAF evidence that an exact checkpoint was resumed under its original version."""

    checkpoint_ref: str
    execution_ref: str
    agent_id: str
    tenant_ref: str
    specification_version: str
    specification_version_ref: str
    transition_id: str
    resumed_at: datetime

    def __post_init__(self) -> None:
        for field in (
            "checkpoint_ref", "execution_ref", "agent_id", "tenant_ref",
            "specification_version", "specification_version_ref", "transition_id",
        ):
            _required_text(getattr(self, field), field)
        _aware_datetime(self.resumed_at, "resumed_at")


@dataclass(frozen=True, slots=True)
class AgentVersionTransition:
    transition_id: str
    reason: AgentTransitionReason
    source_version: AgentVersionReference
    target_version: AgentVersionReference
    requested_by: str
    requested_at: datetime
    status: AgentTransitionStatus = AgentTransitionStatus.INTERRUPTING
    quiescence_receipt: AgentQuiescenceReceipt | None = None
    approved_by: str | None = None
    approved_at: datetime | None = None

    def __post_init__(self) -> None:
        for field in ("transition_id", "requested_by"):
            _required_text(getattr(self, field), field)
        if not isinstance(self.reason, AgentTransitionReason):
            raise DomainError("reason must be an AgentTransitionReason")
        if not isinstance(self.status, AgentTransitionStatus):
            raise DomainError("status must be an AgentTransitionStatus")
        if not isinstance(self.source_version, AgentVersionReference) or not isinstance(
            self.target_version, AgentVersionReference
        ):
            raise DomainError("source_version and target_version must be AgentVersionReference values")
        if self.source_version == self.target_version:
            raise DomainError("a version transition must target a different version")
        _aware_datetime(self.requested_at, "requested_at")
        if self.status is AgentTransitionStatus.INTERRUPTING:
            if self.quiescence_receipt is not None or self.approved_by is not None or self.approved_at is not None:
                raise DomainError("an interrupting transition cannot contain quiescence or approval")
        elif self.status in {AgentTransitionStatus.QUIESCED, AgentTransitionStatus.APPROVED}:
            if not isinstance(self.quiescence_receipt, AgentQuiescenceReceipt):
                raise DomainError("a quiesced transition requires a quiescence receipt")
            if (
                self.quiescence_receipt.transition_id != self.transition_id
                or self.quiescence_receipt.source_specification_version != self.source_version.specification_version
                or self.quiescence_receipt.source_version_ref != self.source_version.version_ref
            ):
                raise DomainError("quiescence receipt does not match the transition source")
            if self.quiescence_receipt.completed_at < self.requested_at:
                raise DomainError("quiescence cannot precede the transition request")
            if self.status is AgentTransitionStatus.QUIESCED:
                if self.approved_by is not None or self.approved_at is not None:
                    raise DomainError("a quiesced transition cannot contain approval")
            else:
                _required_text(self.approved_by or "", "approved_by")
                if self.approved_at is None:
                    raise DomainError("an approved transition requires approved_at")
                _aware_datetime(self.approved_at, "approved_at")
                if self.approved_at < self.quiescence_receipt.completed_at:
                    raise DomainError("approval cannot precede runtime quiescence")


@dataclass(frozen=True, slots=True)
class AgentRegistration:
    """ALDC's canonical project association and latest approved agent version."""

    project_id: str
    agent_id: str
    name: str
    definition_ref: str
    current_version: AgentVersionReference
    approved_by: str
    approved_at: datetime
    active_transition: AgentVersionTransition | None = None
    execution_interruptions: tuple[AgentExecutionInterruptionRecord, ...] = ()
    last_activation_transition_id: str | None = None

    def __post_init__(self) -> None:
        for field in ("project_id", "agent_id", "name", "definition_ref", "approved_by"):
            _required_text(getattr(self, field), field)
        if not isinstance(self.current_version, AgentVersionReference):
            raise DomainError("current_version must be an AgentVersionReference")
        _aware_datetime(self.approved_at, "approved_at")
        if self.active_transition is not None:
            if not isinstance(self.active_transition, AgentVersionTransition):
                raise DomainError("active_transition must be an AgentVersionTransition")
            if self.active_transition.source_version != self.current_version:
                raise DomainError("active transition source must equal the current version")
        if not isinstance(self.execution_interruptions, (tuple, list)):
            raise DomainError("execution_interruptions must be a sequence")
        interruptions = tuple(self.execution_interruptions)
        checkpoint_refs: set[str] = set()
        for item in interruptions:
            if not isinstance(item, AgentExecutionInterruptionRecord):
                raise DomainError("execution_interruptions contains an invalid record")
            if item.agent_id != self.agent_id:
                raise DomainError("execution interruption belongs to another agent")
            if item.checkpoint_ref in checkpoint_refs:
                raise DomainError("execution interruption checkpoint references must be unique")
            checkpoint_refs.add(item.checkpoint_ref)
        object.__setattr__(self, "execution_interruptions", interruptions)
        if self.last_activation_transition_id is not None:
            _required_text(self.last_activation_transition_id, "last_activation_transition_id")

    @property
    def execution_enabled(self) -> bool:
        """New execution admission is closed while a version transition is active."""
        return self.active_transition is None


@dataclass(frozen=True, slots=True)
class AgentVersionActivation:
    registration: AgentRegistration
    transition_id: str
    reason: AgentTransitionReason
    checkpoints_to_resume: tuple[AgentExecutionCheckpointReference, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.registration, AgentRegistration):
            raise DomainError("registration must be an AgentRegistration")
        _required_text(self.transition_id, "transition_id")
        if not isinstance(self.reason, AgentTransitionReason):
            raise DomainError("reason must be an AgentTransitionReason")
        if not isinstance(self.checkpoints_to_resume, (tuple, list)):
            raise DomainError("checkpoints_to_resume must be a sequence")
        checkpoints = tuple(self.checkpoints_to_resume)
        if any(not isinstance(item, AgentExecutionCheckpointReference) for item in checkpoints):
            raise DomainError("checkpoints_to_resume contains an invalid checkpoint")
        if any(
            item.agent_id != self.registration.agent_id
            or item.specification_version != self.registration.current_version.specification_version
            or item.specification_version_ref != self.registration.current_version.version_ref
            for item in checkpoints
        ):
            raise DomainError("resume checkpoints must target the activated agent version")
        object.__setattr__(self, "checkpoints_to_resume", checkpoints)


def register_agent(
    project: Project,
    *,
    agent_id: str,
    name: str,
    definition_ref: str,
    initial_version: AgentVersionReference,
    registered_by: Actor,
    at: datetime,
) -> AgentRegistration:
    """Register one NAF-issued technical identity as an instance in a project."""
    if not isinstance(project, Project):
        raise DomainError("project must be a Project")
    if not isinstance(registered_by, Actor) or registered_by.kind is not ActorKind.HUMAN:
        raise DomainError("agent registration must be attributed to a human actor")
    _aware_datetime(at, "at")
    return AgentRegistration(
        project_id=project.project_id,
        agent_id=agent_id,
        name=name,
        definition_ref=definition_ref,
        current_version=initial_version,
        approved_by=registered_by.actor_id,
        approved_at=at,
    )


def begin_agent_version_transition(
    registration: AgentRegistration,
    *,
    transition_id: str,
    reason: AgentTransitionReason,
    target_version: AgentVersionReference,
    requested_by: Actor,
    at: datetime,
) -> AgentRegistration:
    """Close new execution admission by opening one pending version transition."""
    if not isinstance(registration, AgentRegistration):
        raise DomainError("registration must be an AgentRegistration")
    _required_text(transition_id, "transition_id")
    if registration.active_transition is not None:
        raise DomainError("an agent version transition is already active")
    unresolved_current_checkpoints = [
        item for item in registration.execution_interruptions
        if item.source_version_ref == registration.current_version.version_ref
        and item.resumed_at is None
    ]
    if unresolved_current_checkpoints:
        raise DomainError("checkpoints for the current version must resume before another transition")
    if not isinstance(requested_by, Actor) or requested_by.kind is not ActorKind.HUMAN:
        raise DomainError("agent version transition must be requested by a human actor")
    if not isinstance(reason, AgentTransitionReason):
        raise DomainError("reason must be an AgentTransitionReason")
    if not isinstance(target_version, AgentVersionReference):
        raise DomainError("target_version must be an AgentVersionReference")
    if target_version == registration.current_version:
        raise DomainError("target_version is already the current version")
    _aware_datetime(at, "at")
    if any(item.transition_id == transition_id for item in registration.execution_interruptions):
        raise DomainError("transition_id has already been used for an interruption")
    transition = AgentVersionTransition(
        transition_id=transition_id,
        reason=reason,
        source_version=registration.current_version,
        target_version=target_version,
        requested_by=requested_by.actor_id,
        requested_at=at,
    )
    return replace(registration, active_transition=transition)


def record_agent_quiescence(
    registration: AgentRegistration,
    receipt: AgentQuiescenceReceipt,
) -> AgentRegistration:
    """Accept NAF's exact-scope proof that all executions of the source version stopped."""
    if not isinstance(registration, AgentRegistration):
        raise DomainError("registration must be an AgentRegistration")
    if not isinstance(receipt, AgentQuiescenceReceipt):
        raise DomainError("receipt must be an AgentQuiescenceReceipt")
    transition = registration.active_transition
    if transition is None or transition.status is not AgentTransitionStatus.INTERRUPTING:
        raise DomainError("agent must have an interrupting version transition")
    if (
        receipt.agent_id != registration.agent_id
        or receipt.source_specification_version != transition.source_version.specification_version
        or receipt.source_version_ref != transition.source_version.version_ref
        or receipt.transition_id != transition.transition_id
    ):
        raise DomainError("quiescence receipt does not match the active agent transition")
    if receipt.completed_at < transition.requested_at:
        raise DomainError("quiescence cannot precede the active transition request")
    if any(checkpoint.interrupted_at < transition.requested_at for checkpoint in receipt.checkpoints):
        raise DomainError("an execution interruption cannot precede the version transition")
    existing_refs = {item.checkpoint_ref for item in registration.execution_interruptions}
    if any(checkpoint.checkpoint_ref in existing_refs for checkpoint in receipt.checkpoints):
        raise DomainError("quiescence receipt repeats a previously recorded checkpoint")
    records = tuple(
        AgentExecutionInterruptionRecord(
            checkpoint=checkpoint,
            reason=transition.reason,
            transition_id=transition.transition_id,
        )
        for checkpoint in receipt.checkpoints
    )
    quiesced = replace(
        transition,
        status=AgentTransitionStatus.QUIESCED,
        quiescence_receipt=receipt,
    )
    return replace(
        registration,
        active_transition=quiesced,
        execution_interruptions=registration.execution_interruptions + records,
    )


def approve_agent_version_transition(
    registration: AgentRegistration,
    *,
    approved_by: Actor,
    at: datetime,
) -> AgentRegistration:
    """Record the formal ALDC approval after runtime quiescence is proven."""
    if not isinstance(registration, AgentRegistration):
        raise DomainError("registration must be an AgentRegistration")
    transition = registration.active_transition
    if transition is None or transition.status is not AgentTransitionStatus.QUIESCED:
        raise DomainError("agent version transition must be quiesced before approval")
    if not isinstance(approved_by, Actor) or approved_by.kind is not ActorKind.HUMAN:
        raise DomainError("agent version approval requires a human actor")
    _aware_datetime(at, "at")
    if at < transition.quiescence_receipt.completed_at:
        raise DomainError("approval cannot precede runtime quiescence")
    approved = replace(
        transition,
        status=AgentTransitionStatus.APPROVED,
        approved_by=approved_by.actor_id,
        approved_at=at,
    )
    return replace(registration, active_transition=approved)


def activate_agent_version_transition(
    registration: AgentRegistration,
    *,
    activated_by: Actor,
    at: datetime,
) -> AgentVersionActivation:
    """Activate the approved target and return only checkpoints for its exact version."""
    if not isinstance(registration, AgentRegistration):
        raise DomainError("registration must be an AgentRegistration")
    transition = registration.active_transition
    if transition is None or transition.status is not AgentTransitionStatus.APPROVED:
        raise DomainError("agent version transition requires formal approval before activation")
    if not isinstance(activated_by, Actor) or activated_by.kind is not ActorKind.HUMAN:
        raise DomainError("agent version activation must be attributed to a human actor")
    _aware_datetime(at, "at")
    if at < (transition.approved_at or transition.requested_at):
        raise DomainError("activation cannot precede formal approval")
    updated = replace(
        registration,
        current_version=transition.target_version,
        approved_by=transition.approved_by or registration.approved_by,
        approved_at=transition.approved_at or at,
        active_transition=None,
        last_activation_transition_id=transition.transition_id,
    )
    eligible_records = tuple(
        item for item in updated.execution_interruptions
        if item.source_version_ref == updated.current_version.version_ref
        and item.resumed_at is None
    )
    # The complete opaque checkpoint descriptor is retained by reference;
    # snapshot bytes remain exclusively in the NAF/runtime checkpoint store.
    checkpoints_to_resume = tuple(item.checkpoint for item in eligible_records)
    return AgentVersionActivation(
        registration=updated,
        transition_id=transition.transition_id,
        reason=transition.reason,
        checkpoints_to_resume=checkpoints_to_resume,
    )


def record_agent_execution_resumed(
    registration: AgentRegistration,
    receipt: AgentExecutionResumeReceipt,
) -> AgentRegistration:
    """Mark one checkpoint resumed after a matching NAF resume receipt."""
    if not isinstance(registration, AgentRegistration):
        raise DomainError("registration must be an AgentRegistration")
    if not isinstance(receipt, AgentExecutionResumeReceipt):
        raise DomainError("receipt must be an AgentExecutionResumeReceipt")
    if registration.active_transition is not None:
        raise DomainError("execution cannot resume while a version transition is active")
    if receipt.agent_id != registration.agent_id:
        raise DomainError("resume receipt belongs to another agent")
    if (
        receipt.specification_version != registration.current_version.specification_version
        or receipt.specification_version_ref != registration.current_version.version_ref
    ):
        raise DomainError("checkpoint can resume only under its exact active specification version and immutable reference")
    if receipt.transition_id != registration.last_activation_transition_id:
        raise DomainError("resume receipt does not belong to the latest activation")
    record_index = next(
        (
            index for index, item in enumerate(registration.execution_interruptions)
            if item.checkpoint_ref == receipt.checkpoint_ref
        ),
        None,
    )
    if record_index is None:
        raise DomainError("resume receipt references an unknown checkpoint")
    record = registration.execution_interruptions[record_index]
    if (
        record.execution_ref != receipt.execution_ref
        or record.agent_id != receipt.agent_id
        or record.checkpoint.tenant_ref != receipt.tenant_ref
        or record.checkpoint.specification_version != receipt.specification_version
        or record.source_version_ref != receipt.specification_version_ref
    ):
        raise DomainError("resume receipt does not match the recorded interruption")
    if record.resumed_at is not None:
        raise DomainError("checkpoint has already been resumed")
    updated_record = replace(
        record,
        resumed_at=receipt.resumed_at,
        resumed_by_transition_id=receipt.transition_id,
    )
    records = list(registration.execution_interruptions)
    records[record_index] = updated_record
    return replace(registration, execution_interruptions=tuple(records))

