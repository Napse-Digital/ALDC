"""Typed engineering targets and scoped execution authorization.

These records describe ALDC authority. They do not resolve repository URLs,
authenticate GitHub principals, or enforce permissions in an external process.
Those responsibilities belong to the application/adapters and sandbox.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from .errors import DomainError
from .models import ChangeAggregate, WorkUnit, _aware_datetime, _required_text


class TargetKind(str, Enum):
    REPOSITORY = "repository"
    SERVICE = "service"
    ENVIRONMENT = "environment"
    REGISTRY = "registry"


@dataclass(frozen=True, slots=True)
class TargetRef:
    """Stable logical target; locator resolution is owned by an external adapter."""

    target_id: str
    kind: TargetKind
    provider: str
    locator: str
    immutable_revision_required: bool = True

    def __post_init__(self) -> None:
        for field in ("target_id", "provider", "locator"):
            _required_text(getattr(self, field), field)
        if not isinstance(self.kind, TargetKind):
            raise DomainError("kind must be a TargetKind")
        if not isinstance(self.immutable_revision_required, bool):
            raise DomainError("immutable_revision_required must be boolean")


@dataclass(frozen=True, slots=True)
class AuthorizationGrant:
    """Human-issued, scope-revision-bound permission for one principal and target."""

    grant_id: str
    principal_id: str
    change_id: str
    scope_revision_id: str
    target_ref: str
    allowed_actions: tuple[str, ...]
    issued_by: str
    issued_at: datetime
    expires_at: datetime | None = None

    def __post_init__(self) -> None:
        for field in (
            "grant_id", "principal_id", "change_id", "scope_revision_id",
            "target_ref", "issued_by",
        ):
            _required_text(getattr(self, field), field)
        if not self.allowed_actions:
            raise DomainError("allowed_actions must not be empty")
        for action in self.allowed_actions:
            _required_text(action, "allowed_actions")
        if len(self.allowed_actions) != len(set(self.allowed_actions)):
            raise DomainError("allowed_actions must not contain duplicates")
        _aware_datetime(self.issued_at, "issued_at")
        if self.expires_at is not None:
            _aware_datetime(self.expires_at, "expires_at")
            if self.expires_at <= self.issued_at:
                raise DomainError("expires_at must be later than issued_at")


def authorize_work_unit_target(
    aggregate: ChangeAggregate,
    work_unit: WorkUnit,
    grant: AuthorizationGrant,
    *,
    principal_id: str,
    action: str,
    at: datetime,
) -> None:
    """Raise DomainError unless the grant authorizes this exact current WorkUnit scope."""
    _required_text(principal_id, "principal_id")
    _required_text(action, "action")
    _aware_datetime(at, "at")
    if work_unit.change_id != aggregate.change.change_id:
        raise DomainError("WorkUnit belongs to another Change")
    canonical_unit = next(
        (item for item in aggregate.work_units if item.work_unit_id == work_unit.work_unit_id),
        None,
    )
    if canonical_unit is None:
        raise DomainError("WorkUnit is not part of the Change aggregate")
    if canonical_unit != work_unit:
        raise DomainError("WorkUnit does not match the canonical aggregate record")
    if work_unit.target_ref is None:
        raise DomainError("WorkUnit must have a target before external execution")
    scope = aggregate.current_scope_revision
    if work_unit.target_ref not in scope.targets:
        raise DomainError("WorkUnit target is outside the current ScopeRevision")
    if grant.change_id != aggregate.change.change_id:
        raise DomainError("AuthorizationGrant belongs to another Change")
    if grant.scope_revision_id != scope.scope_revision_id:
        raise DomainError("AuthorizationGrant is stale for the current ScopeRevision")
    if grant.target_ref != work_unit.target_ref:
        raise DomainError("AuthorizationGrant does not authorize this WorkUnit target")
    if grant.principal_id != principal_id:
        raise DomainError("AuthorizationGrant belongs to another principal")
    if action not in grant.allowed_actions:
        raise DomainError("AuthorizationGrant does not allow this action")
    if at < grant.issued_at:
        raise DomainError("AuthorizationGrant is not yet valid")
    if grant.expires_at is not None and at >= grant.expires_at:
        raise DomainError("AuthorizationGrant has expired")
