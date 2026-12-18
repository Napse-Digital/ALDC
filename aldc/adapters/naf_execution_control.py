"""Strict mapping of NAF version-transition receipts into ALDC domain values.

The mapper validates response data against trusted transition context supplied by
the ALDC application layer. A payload cannot choose its own agent, tenant,
source version or transition identity.
"""
from __future__ import annotations

from datetime import datetime
from typing import Any, Mapping

from aldc.adapters.naf import NafProtocolError
from aldc.core import (
    AgentExecutionCheckpointReference,
    AgentExecutionResumeReceipt,
    AgentQuiescenceReceipt,
    DomainError,
)


def _object(value: object, field: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise NafProtocolError(f"NAF response field {field} must be an object")
    return value


def _text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise NafProtocolError(f"NAF response field {field} must be a non-empty string")
    return value


def _boolean(value: object, field: str) -> bool:
    if not isinstance(value, bool):
        raise NafProtocolError(f"NAF response field {field} must be a boolean")
    return value


def _non_negative_int(value: object, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise NafProtocolError(f"NAF response field {field} must be a non-negative integer")
    return value


def _string_tuple(value: object, field: str) -> tuple[str, ...]:
    if not isinstance(value, list):
        raise NafProtocolError(f"NAF response field {field} must be a list")
    values = tuple(_text(item, field) for item in value)
    if len(values) != len(set(values)):
        raise NafProtocolError(f"NAF response field {field} must not contain duplicates")
    return values


def _timestamp(value: object, field: str) -> datetime:
    raw = _text(value, field)
    try:
        normalized = raw[:-1] + "+00:00" if raw.endswith(("Z", "z")) else raw
        parsed = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise NafProtocolError(f"NAF response field {field} must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise NafProtocolError(f"NAF response field {field} must include a timezone")
    return parsed


def _expected_context(
    *,
    expected_agent_id: str,
    expected_tenant_ref: str,
    expected_specification_version: str,
    expected_specification_version_ref: str,
    expected_transition_id: str,
) -> tuple[str, str, str, str, str]:
    expected = (
        _text(expected_agent_id, "expected_agent_id"),
        _text(expected_tenant_ref, "expected_tenant_ref"),
        _text(expected_specification_version, "expected_specification_version"),
        _text(expected_specification_version_ref, "expected_specification_version_ref"),
        _text(expected_transition_id, "expected_transition_id"),
    )
    return expected


def _require_equal(payload: Mapping[str, Any], field: str, expected: str) -> None:
    actual = _text(payload.get(field), field)
    if actual != expected:
        raise NafProtocolError(f"NAF response field {field} does not match the active ALDC transition")


def _map_checkpoint(value: object, *, context: tuple[str, str, str, str]) -> AgentExecutionCheckpointReference:
    payload = _object(value, "checkpoint")
    expected_agent, expected_tenant, expected_semantic, expected_ref = context

    _require_equal(payload, "agent_id", expected_agent)
    _require_equal(payload, "tenant_ref", expected_tenant)
    _require_equal(payload, "specification_version", expected_semantic)
    _require_equal(payload, "specification_version_ref", expected_ref)

    try:
        return AgentExecutionCheckpointReference(
            checkpoint_ref=_text(payload.get("checkpoint_ref"), "checkpoint_ref"),
            execution_ref=_text(payload.get("execution_ref"), "execution_ref"),
            agent_id=expected_agent,
            tenant_ref=expected_tenant,
            specification_version=expected_semantic,
            specification_version_ref=expected_ref,
            checkpoint_format=_text(payload.get("checkpoint_format"), "checkpoint_format"),
            checkpoint_digest=_text(payload.get("checkpoint_digest"), "checkpoint_digest"),
            unresolved_effect_refs=_string_tuple(
                payload.get("unresolved_effect_refs"), "unresolved_effect_refs"
            ),
            created_at=_timestamp(payload.get("created_at"), "created_at"),
            interrupted_at=_timestamp(payload.get("interrupted_at"), "interrupted_at"),
        )
    except (DomainError, ValueError, TypeError) as exc:
        raise NafProtocolError("NAF checkpoint metadata violates the ALDC domain contract") from exc


def map_naf_quiescence_receipt(
    payload: object,
    *,
    expected_agent_id: str,
    expected_tenant_ref: str,
    expected_specification_version: str,
    expected_specification_version_ref: str,
    expected_transition_id: str,
) -> AgentQuiescenceReceipt:
    """Validate and map a NAF quiescence receipt using trusted ALDC context."""
    expected_agent, expected_tenant, expected_semantic, expected_ref, expected_transition = (
        _expected_context(
            expected_agent_id=expected_agent_id,
            expected_tenant_ref=expected_tenant_ref,
            expected_specification_version=expected_specification_version,
            expected_specification_version_ref=expected_specification_version_ref,
            expected_transition_id=expected_transition_id,
        )
    )
    data = _object(payload, "quiescence_receipt")
    _require_equal(data, "agent_id", expected_agent)
    _require_equal(data, "tenant_ref", expected_tenant)
    _require_equal(data, "specification_version", expected_semantic)
    _require_equal(data, "specification_version_ref", expected_ref)
    _require_equal(data, "transition_ref", expected_transition)

    admission_closed = _boolean(data.get("admission_closed"), "admission_closed")
    observed = _non_negative_int(
        data.get("observed_running_execution_count"), "observed_running_execution_count"
    )
    running = _non_negative_int(data.get("running_execution_count"), "running_execution_count")
    raw_interruptions = data.get("interruptions")
    if not isinstance(raw_interruptions, list):
        raise NafProtocolError("NAF response field interruptions must be a list")

    mapped_interruptions = []
    for index, raw in enumerate(raw_interruptions):
        item = _object(raw, f"interruptions[{index}]")
        reason = _text(item.get("reason"), f"interruptions[{index}].reason")
        if reason != "version_transition":
            raise NafProtocolError("NAF interruption reason is not version_transition")
        checkpoint = _map_checkpoint(
            item.get("checkpoint"),
            context=(expected_agent, expected_tenant, expected_semantic, expected_ref),
        )
        interrupted_at = _timestamp(
            item.get("interrupted_at"), f"interruptions[{index}].interrupted_at"
        )
        if interrupted_at != checkpoint.interrupted_at:
            raise NafProtocolError("NAF interruption timestamp does not match checkpoint metadata")
        mapped_interruptions.append(checkpoint)

    try:
        return AgentQuiescenceReceipt(
            agent_id=expected_agent,
            tenant_ref=expected_tenant,
            source_specification_version=expected_semantic,
            source_version_ref=expected_ref,
            transition_id=expected_transition,
            admission_closed=admission_closed,
            observed_running_execution_count=observed,
            running_execution_count=running,
            checkpoints=tuple(mapped_interruptions),
            completed_at=_timestamp(data.get("completed_at"), "completed_at"),
        )
    except (DomainError, ValueError, TypeError) as exc:
        raise NafProtocolError("NAF quiescence receipt violates the ALDC domain contract") from exc


def map_naf_execution_resume_receipt(
    payload: object,
    *,
    expected_agent_id: str,
    expected_tenant_ref: str,
    expected_specification_version: str,
    expected_specification_version_ref: str,
    expected_transition_id: str,
) -> AgentExecutionResumeReceipt:
    """Validate a NAF resume receipt against the checkpoint selected by ALDC."""
    expected_agent, expected_tenant, expected_semantic, expected_ref, expected_transition = (
        _expected_context(
            expected_agent_id=expected_agent_id,
            expected_tenant_ref=expected_tenant_ref,
            expected_specification_version=expected_specification_version,
            expected_specification_version_ref=expected_specification_version_ref,
            expected_transition_id=expected_transition_id,
        )
    )
    data = _object(payload, "resume_receipt")
    _require_equal(data, "agent_id", expected_agent)
    _require_equal(data, "tenant_ref", expected_tenant)
    _require_equal(data, "specification_version", expected_semantic)
    _require_equal(data, "specification_version_ref", expected_ref)
    _require_equal(data, "transition_ref", expected_transition)

    try:
        return AgentExecutionResumeReceipt(
            checkpoint_ref=_text(data.get("checkpoint_ref"), "checkpoint_ref"),
            execution_ref=_text(data.get("execution_ref"), "execution_ref"),
            agent_id=expected_agent,
            tenant_ref=expected_tenant,
            specification_version=expected_semantic,
            specification_version_ref=expected_ref,
            transition_id=expected_transition,
            resumed_at=_timestamp(data.get("resumed_at"), "resumed_at"),
        )
    except (DomainError, ValueError, TypeError) as exc:
        raise NafProtocolError("NAF resume receipt violates the ALDC domain contract") from exc
