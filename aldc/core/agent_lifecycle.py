"""Project-scoped agent registration and Git-backed version approval.

ALDC stores the current approved reference only. Git remains the durable
history for prior specification versions; NAF owns technical identity issuance.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, replace
from datetime import datetime

from .errors import DomainError
from .models import Actor, ActorKind, Project, _aware_datetime, _required_text


_SHA40 = re.compile(r"^[0-9a-f]{40}$")
_SHA256 = re.compile(r"^sha256:[0-9a-f]{64}$")


@dataclass(frozen=True, slots=True)
class AgentVersionReference:
    """Immutable pointer to an agent specification stored in GitHub."""

    version_ref: str
    repository: str
    commit_sha: str
    specification_path: str
    specification_digest: str

    def __post_init__(self) -> None:
        for field in ("version_ref", "repository", "specification_path"):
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
class AgentRegistration:
    """ALDC's canonical project association and latest approved agent version."""

    project_id: str
    agent_id: str
    name: str
    definition_ref: str
    current_version: AgentVersionReference
    approved_by: str
    approved_at: datetime

    def __post_init__(self) -> None:
        for field in ("project_id", "agent_id", "name", "definition_ref", "approved_by"):
            _required_text(getattr(self, field), field)
        if not isinstance(self.current_version, AgentVersionReference):
            raise DomainError("current_version must be an AgentVersionReference")
        _aware_datetime(self.approved_at, "approved_at")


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


def approve_agent_version(
    registration: AgentRegistration,
    *,
    candidate: AgentVersionReference,
    approved_by: Actor,
    at: datetime,
) -> AgentRegistration:
    """Approve and activate one exact Git version, including a rollback target.

    The operation replaces the single current pointer. Previous versions remain
    available through the immutable Git commit history, not ALDC's registry.
    """
    if not isinstance(registration, AgentRegistration):
        raise DomainError("registration must be an AgentRegistration")
    if not isinstance(candidate, AgentVersionReference):
        raise DomainError("candidate must be an AgentVersionReference")
    if not isinstance(approved_by, Actor) or approved_by.kind is not ActorKind.HUMAN:
        raise DomainError("agent version approval requires a human actor")
    _aware_datetime(at, "at")
    return replace(
        registration,
        current_version=candidate,
        approved_by=approved_by.actor_id,
        approved_at=at,
    )
