"""Outbound adapter for the NAF agent-foundation HTTP contract.

This module is an infrastructure adapter. It does not own ALDC lifecycle state,
qualify agents, or authorize runtime effects.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
import math
from typing import Any, Mapping, Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse
from urllib.request import (
    HTTPRedirectHandler,
    Request,
    build_opener,
)


class NafAdapterError(RuntimeError):
    """Base error for the NAF integration boundary."""


class NafAuthorizationError(NafAdapterError):
    """NAF rejected integration authentication or authorization."""


class NafNotFoundError(NafAdapterError):
    """The requested NAF resource does not exist or is not visible."""


class NafConflictError(NafAdapterError):
    """NAF reported an idempotency or resource-version conflict."""


class NafValidationError(NafAdapterError):
    """NAF rejected the submitted technical contract."""


class NafDependencyUnavailableError(NafAdapterError):
    """NAF or the ALDC token provider could not be reached reliably."""


class NafProtocolError(NafAdapterError):
    """NAF returned a success response that violates the documented contract."""


class NafIntegrationIndeterminateError(NafAdapterError):
    """An effectful POST may have been accepted; do not blindly retry it."""

    def __init__(self, *, idempotency_key: str, correlation_id: str) -> None:
        super().__init__(
            "NAF operation outcome is indeterminate; reconcile before retrying"
        )
        self.idempotency_key = idempotency_key
        self.correlation_id = correlation_id


@dataclass(frozen=True, slots=True)
class NafHttpResponse:
    status_code: int
    body: bytes


class NafJsonTransport(Protocol):
    def request(
        self,
        *,
        method: str,
        url: str,
        headers: Mapping[str, str],
        body: bytes | None,
        timeout_seconds: float,
        max_response_bytes: int,
    ) -> NafHttpResponse: ...


class NafAccessTokenProvider(Protocol):
    def get_access_token(self, *, audience: str) -> str: ...


@dataclass(frozen=True, slots=True)
class NafAgentIdentity:
    agent_id: str
    display_name: str
    created_at: str
    status: str | None = None
    aldc_subject_ref: str | None = None


@dataclass(frozen=True, slots=True)
class NafSpecificationValidation:
    valid: bool
    schema_version: str
    errors: tuple[Mapping[str, Any], ...]
    warnings: tuple[Mapping[str, Any], ...]
    supported_capabilities: tuple[str, ...] = ()
    unsupported_capabilities: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class NafRuntimeBinding:
    runtime_binding_id: str
    agent_id: str
    implementation_ref: str
    runtime_type: str
    implementation_version: str
    capabilities: tuple[str, ...]
    status: str
    registered_at: str


@dataclass(frozen=True, slots=True)
class NafEvaluationRun:
    evaluation_run_id: str
    agent_id: str
    status: str
    started_at: str
    result_ref: str | None = None
    evidence_refs: tuple[str, ...] = ()


class _NoRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Do not forward an Authorization header or POST body to a redirect target.
        return None


class UrllibNafJsonTransport:
    """Small HTTPS-only JSON transport with bounded response reads and no redirects."""

    def __init__(self) -> None:
        self._opener = build_opener(_NoRedirectHandler())

    def request(
        self,
        *,
        method: str,
        url: str,
        headers: Mapping[str, str],
        body: bytes | None,
        timeout_seconds: float,
        max_response_bytes: int,
    ) -> NafHttpResponse:
        request = Request(
            url=url,
            data=body,
            headers=dict(headers),
            method=method,
        )
        try:
            response = self._opener.open(request, timeout=timeout_seconds)
        except HTTPError as exc:
            try:
                payload = exc.read(max_response_bytes + 1)
            finally:
                exc.close()
            return NafHttpResponse(status_code=exc.code, body=payload)
        except (URLError, TimeoutError, OSError) as exc:
            # Do not propagate exception messages; urllib errors can include
            # transport details or URLs and must not expose request material.
            raise NafDependencyUnavailableError("NAF transport is unavailable") from exc

        try:
            payload = response.read(max_response_bytes + 1)
            status_code = int(response.status)
        finally:
            response.close()
        return NafHttpResponse(status_code=status_code, body=payload)


def _required_text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value


def _json_object(value: object, field: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{field} must be a JSON object")
    try:
        encoded = json.dumps(value, allow_nan=False, separators=(",", ":"))
        decoded = json.loads(encoded)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} must contain finite JSON-compatible values") from exc
    return decoded


def _string_tuple(value: object, field: str) -> tuple[str, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or any(
        not isinstance(item, str) or not item.strip() for item in value
    ):
        raise NafProtocolError(f"NAF response field {field} is invalid")
    return tuple(value)


def _mapping_tuple(value: object, field: str) -> tuple[Mapping[str, Any], ...]:
    if not isinstance(value, list) or any(not isinstance(item, dict) for item in value):
        raise NafProtocolError(f"NAF response field {field} is invalid")
    return tuple(dict(item) for item in value)


class NafAgentFoundationAdapter:
    """ALDC client for NAF identity, specification, runtime-binding and evaluation operations.

    The token provider must mint a service access token for the configured NAF
    audience. Tokens are requested for each call and are never cached by this
    adapter. The published NAF OpenAPI contract is the client contract; an
    installed NAF HTTP composition root is a separate deployment prerequisite.
    """

    def __init__(
        self,
        *,
        base_url: str,
        audience: str,
        token_provider: NafAccessTokenProvider,
        transport: NafJsonTransport | None = None,
        timeout_seconds: float = 5.0,
        max_response_bytes: int = 1_048_576,
    ) -> None:
        if not isinstance(base_url, str) or not base_url.strip():
            raise ValueError("base_url must be a non-empty HTTPS URL")
        parsed = urlparse(base_url)
        if (
            parsed.scheme != "https"
            or not parsed.netloc
            or parsed.username is not None
            or parsed.password is not None
            or parsed.query
            or parsed.fragment
        ):
            raise ValueError("NAF base_url must be HTTPS and must not contain userinfo/query/fragment")
        if parsed.path not in ("", "/"):
            raise ValueError("NAF base_url must be an origin; version prefix is managed by the adapter")
        _required_text(audience, "audience")
        if token_provider is None or not callable(
            getattr(token_provider, "get_access_token", None)
        ):
            raise ValueError("token_provider must implement get_access_token(audience=...)")
        if (
            isinstance(timeout_seconds, bool)
            or not isinstance(timeout_seconds, (int, float))
            or not math.isfinite(timeout_seconds)
            or timeout_seconds <= 0
            or timeout_seconds > 30
        ):
            raise ValueError("timeout_seconds must be between zero and 30 seconds")
        if (
            isinstance(max_response_bytes, bool)
            or not isinstance(max_response_bytes, int)
            or max_response_bytes < 1
            or max_response_bytes > 4_194_304
        ):
            raise ValueError("max_response_bytes must be between 1 byte and 4 MiB")

        self.base_url = f"{parsed.scheme}://{parsed.netloc}"
        self.audience = audience
        self._token_provider = token_provider
        self._transport = transport or UrllibNafJsonTransport()
        self.timeout_seconds = float(timeout_seconds)
        self.max_response_bytes = max_response_bytes

    @staticmethod
    def _agent_path(agent_id: str, suffix: str = "") -> str:
        _required_text(agent_id, "agent_id")
        return f"/v1/agents/{quote(agent_id, safe='')}{suffix}"

    def _request(
        self,
        *,
        method: str,
        path: str,
        correlation_id: str,
        body: Mapping[str, Any] | None = None,
        idempotency_key: str | None = None,
        effectful: bool = False,
    ) -> dict[str, Any]:
        _required_text(correlation_id, "correlation_id")
        if effectful:
            _required_text(idempotency_key, "idempotency_key")
        try:
            token = self._token_provider.get_access_token(audience=self.audience)
        except Exception:
            raise NafDependencyUnavailableError(
                "ALDC access-token provider is unavailable"
            ) from None
        if not isinstance(token, str) or not token.strip():
            raise NafAuthorizationError("ALDC access-token provider returned no bearer token")

        headers = {
            "Accept": "application/json",
            "Authorization": f"Bearer {token}",
            "X-Correlation-ID": correlation_id,
        }
        payload = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            payload = json.dumps(
                _json_object(dict(body), "request body"),
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
                allow_nan=False,
            ).encode("utf-8")
        if effectful:
            headers["Idempotency-Key"] = idempotency_key

        url = f"{self.base_url}{path}"
        try:
            response = self._transport.request(
                method=method,
                url=url,
                headers=headers,
                body=payload,
                timeout_seconds=self.timeout_seconds,
                max_response_bytes=self.max_response_bytes,
            )
        except Exception:
            if effectful:
                raise NafIntegrationIndeterminateError(
                    idempotency_key=idempotency_key,
                    correlation_id=correlation_id,
                ) from None
            raise NafDependencyUnavailableError("NAF transport is unavailable") from None

        response_status = getattr(response, "status_code", None)
        response_body = getattr(response, "body", None)
        if (
            isinstance(response_status, bool)
            or not isinstance(response_status, int)
            or not isinstance(response_body, bytes)
        ):
            raise NafProtocolError("NAF transport returned an invalid response envelope")
        if len(response_body) > self.max_response_bytes:
            raise NafProtocolError("NAF response exceeded the configured size limit")
        if 300 <= response_status < 400:
            if effectful:
                raise NafIntegrationIndeterminateError(
                    idempotency_key=idempotency_key,
                    correlation_id=correlation_id,
                )
            raise NafDependencyUnavailableError("NAF returned a redirect; redirects are not followed")
        if response_status in (401, 403):
            raise NafAuthorizationError("NAF rejected integration authentication or authorization")
        if response_status == 404:
            raise NafNotFoundError("NAF resource was not found")
        if response_status == 409:
            raise NafConflictError("NAF reported an idempotency or resource conflict")
        if response_status in (400, 422):
            raise NafValidationError("NAF rejected the submitted contract")
        if response_status >= 500:
            if effectful:
                raise NafIntegrationIndeterminateError(
                    idempotency_key=idempotency_key,
                    correlation_id=correlation_id,
                )
            raise NafDependencyUnavailableError("NAF service is unavailable")
        if not 200 <= response_status < 300:
            raise NafAdapterError(f"NAF returned unexpected HTTP status {response_status}")
        try:
            result = json.loads(response_body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise NafProtocolError("NAF returned a malformed JSON response") from exc
        if not isinstance(result, dict):
            raise NafProtocolError("NAF success response must be a JSON object")
        return result

    def create_agent_identity(
        self,
        *,
        display_name: str,
        aldc_subject_ref: str,
        requested_by: str,
        idempotency_key: str,
        correlation_id: str,
        metadata: Mapping[str, Any] | None = None,
    ) -> NafAgentIdentity:
        payload: dict[str, Any] = {
            "display_name": _required_text(display_name, "display_name"),
            "aldc_subject_ref": _required_text(aldc_subject_ref, "aldc_subject_ref"),
            # Attribution metadata only. NAF must derive authenticated actor
            # authority from the bearer principal, never from this value.
            "requested_by": _required_text(requested_by, "requested_by"),
        }
        if metadata is not None:
            payload["metadata"] = _json_object(dict(metadata), "metadata")
        result = self._request(
            method="POST",
            path="/v1/agents",
            correlation_id=correlation_id,
            body=payload,
            idempotency_key=idempotency_key,
            effectful=True,
        )
        required = ("agent_id", "display_name", "created_at")
        if any(not isinstance(result.get(key), str) or not result[key].strip() for key in required):
            raise NafProtocolError("NAF AgentIdentity response is missing required fields")
        return NafAgentIdentity(
            agent_id=result["agent_id"],
            display_name=result["display_name"],
            created_at=result["created_at"],
            status=result.get("status") if isinstance(result.get("status"), str) else None,
            aldc_subject_ref=(
                result.get("aldc_subject_ref")
                if isinstance(result.get("aldc_subject_ref"), str) else None
            ),
        )

    def get_agent_identity(
        self, *, agent_id: str, correlation_id: str
    ) -> NafAgentIdentity:
        result = self._request(
            method="GET",
            path=self._agent_path(agent_id),
            correlation_id=correlation_id,
        )
        required = ("agent_id", "display_name", "created_at")
        if any(not isinstance(result.get(key), str) or not result[key].strip() for key in required):
            raise NafProtocolError("NAF AgentIdentity response is missing required fields")
        return NafAgentIdentity(
            agent_id=result["agent_id"],
            display_name=result["display_name"],
            created_at=result["created_at"],
            status=result.get("status") if isinstance(result.get("status"), str) else None,
            aldc_subject_ref=(
                result.get("aldc_subject_ref")
                if isinstance(result.get("aldc_subject_ref"), str) else None
            ),
        )

    def validate_specification(
        self,
        *,
        agent_id: str,
        specification: Mapping[str, Any],
        correlation_id: str,
    ) -> NafSpecificationValidation:
        result = self._request(
            method="POST",
            path=self._agent_path(agent_id, "/specifications/validate"),
            correlation_id=correlation_id,
            body=_json_object(dict(specification), "specification"),
        )
        valid = result.get("valid")
        schema_version = result.get("schema_version")
        if not isinstance(valid, bool) or not isinstance(schema_version, str) or not schema_version.strip():
            raise NafProtocolError("NAF SpecificationValidation response is invalid")
        return NafSpecificationValidation(
            valid=valid,
            schema_version=schema_version,
            errors=_mapping_tuple(result.get("errors"), "errors"),
            warnings=_mapping_tuple(result.get("warnings"), "warnings"),
            supported_capabilities=_string_tuple(
                result.get("supported_capabilities", []), "supported_capabilities"
            ),
            unsupported_capabilities=_string_tuple(
                result.get("unsupported_capabilities", []), "unsupported_capabilities"
            ),
        )

    def register_runtime_binding(
        self,
        *,
        agent_id: str,
        runtime_binding: Mapping[str, Any],
        idempotency_key: str,
        correlation_id: str,
    ) -> NafRuntimeBinding:
        result = self._request(
            method="POST",
            path=self._agent_path(agent_id, "/runtime-bindings"),
            correlation_id=correlation_id,
            body=_json_object(dict(runtime_binding), "runtime_binding"),
            idempotency_key=idempotency_key,
            effectful=True,
        )
        required = (
            "runtime_binding_id", "agent_id", "implementation_ref",
            "runtime_type", "implementation_version", "status", "registered_at",
        )
        if any(not isinstance(result.get(key), str) or not result[key].strip() for key in required):
            raise NafProtocolError("NAF RuntimeBinding response is missing required fields")
        if result["agent_id"] != agent_id:
            raise NafProtocolError("NAF RuntimeBinding response belongs to a different agent")
        return NafRuntimeBinding(
            runtime_binding_id=result["runtime_binding_id"],
            agent_id=result["agent_id"],
            implementation_ref=result["implementation_ref"],
            runtime_type=result["runtime_type"],
            implementation_version=result["implementation_version"],
            capabilities=_string_tuple(result.get("capabilities"), "capabilities"),
            status=result["status"],
            registered_at=result["registered_at"],
        )

    def request_evaluation(
        self,
        *,
        agent_id: str,
        evaluation: Mapping[str, Any],
        idempotency_key: str,
        correlation_id: str,
    ) -> NafEvaluationRun:
        result = self._request(
            method="POST",
            path=self._agent_path(agent_id, "/evaluations"),
            correlation_id=correlation_id,
            body=_json_object(dict(evaluation), "evaluation"),
            idempotency_key=idempotency_key,
            effectful=True,
        )
        required = ("evaluation_run_id", "agent_id", "status", "started_at")
        if any(not isinstance(result.get(key), str) or not result[key].strip() for key in required):
            raise NafProtocolError("NAF EvaluationRun response is missing required fields")
        if result["agent_id"] != agent_id:
            raise NafProtocolError("NAF EvaluationRun response belongs to a different agent")
        evidence_refs = result.get("evidence_refs", [])
        if evidence_refs is None:
            evidence_refs = []
        return NafEvaluationRun(
            evaluation_run_id=result["evaluation_run_id"],
            agent_id=result["agent_id"],
            status=result["status"],
            started_at=result["started_at"],
            result_ref=result.get("result_ref") if isinstance(result.get("result_ref"), str) else None,
            evidence_refs=_string_tuple(evidence_refs, "evidence_refs"),
        )
