from __future__ import annotations

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import unittest

import jwt
from cryptography.hazmat.primitives.asymmetric import rsa

from aldc.adapters.naf import (
    NafAgentFoundationAdapter,
    NafHttpResponse,
)

try:
    from naf.authentication import OIDCPrincipalAuthenticator
    from naf.http.application import create_app
    from naf.specification import SCHEMA_VERSION
    NAF_HTTP_AVAILABLE = True
    NAF_HTTP_IMPORT_ERROR = None
except ModuleNotFoundError as exc:
    # ALDC core/ordinary CI intentionally does not depend on the NAF package.
    NAF_HTTP_AVAILABLE = False
    NAF_HTTP_IMPORT_ERROR = str(exc)


ISSUER = "https://identity.integration.test/"
AUDIENCE = "naf-api"
JWKS_URL = "https://identity.integration.test/.well-known/jwks.json"
TENANT_REF = "tenant://integration"


class _FakeJwksResolver:
    test_only = True

    def __init__(self, public_key):
        self.public_key = public_key

    def get_signing_key_from_jwt(self, token):
        return SimpleNamespace(key=self.public_key)


class _FakeTokenStatusVerifier:
    test_only = True

    def assert_active(self, **kwargs):
        return None


class _InProcessTokenProvider:
    def __init__(self, token: str):
        self.token = token
        self.audiences = []

    def get_access_token(self, *, audience: str) -> str:
        self.audiences.append(audience)
        if audience != AUDIENCE:
            raise AssertionError("ALDC adapter requested an unexpected token audience")
        return self.token


class _TestClientNafTransport:
    """Adapt Starlette's in-process ASGI TestClient to the ALDC transport port."""

    def __init__(self, client):
        self.client = client
        self.calls = []

    def request(
        self,
        *,
        method,
        url,
        headers,
        body,
        timeout_seconds,
        max_response_bytes,
    ):
        response = self.client.request(
            method=method,
            url=url,
            headers=dict(headers),
            content=body,
        )
        payload = response.content
        if len(payload) > max_response_bytes:
            raise AssertionError("NAF integration response exceeded the ALDC client limit")
        self.calls.append((method, url, dict(headers), response.status_code))
        return NafHttpResponse(status_code=response.status_code, body=payload)


@unittest.skipUnless(
    NAF_HTTP_AVAILABLE,
    "install NAF from its CHG-0010 branch with the [test] extra to run cross-repository HTTP integration",
)
class NafFastApiInProcessIntegrationTests(unittest.TestCase):
    """Drive the actual ALDC adapter through HTTP into the NAF FastAPI application."""

    @classmethod
    def setUpClass(cls):
        cls.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        cls.public_key = cls.private_key.public_key()

    def setUp(self):
        now = datetime.now(timezone.utc)
        token = jwt.encode(
            {
                "iss": ISSUER,
                "aud": AUDIENCE,
                "sub": "service://aldc-integration-test",
                "jti": "aldc-integration-token-1",
                "iat": int((now - timedelta(seconds=5)).timestamp()),
                "exp": int((now + timedelta(minutes=5)).timestamp()),
                "tenant_refs": [TENANT_REF],
                # This is a fixture role supplied by the integration composition,
                # not a new canonical product role.
                "roles": ["naf.integration.test"],
            },
            self.private_key,
            algorithm="RS256",
        )
        authenticator = OIDCPrincipalAuthenticator(
            issuer=ISSUER,
            audience=AUDIENCE,
            jwks_url=JWKS_URL,
            allowed_algorithms=("RS256",),
            jwks_client=_FakeJwksResolver(self.public_key),
            token_status_verifier=_FakeTokenStatusVerifier(),
            require_active_token=True,
            clock=lambda: now,
        )
        role_requirements = {
            "create_agent": ("naf.integration.test",),
            "read_agent": ("naf.integration.test",),
            "validate_specification": ("naf.integration.test",),
            "register_runtime_binding": ("naf.integration.test",),
            "request_evaluation": ("naf.integration.test",),
        }
        self.app = create_app(
            authenticator=authenticator,
            role_requirements=role_requirements,
            reference_only=True,
            strict=False,
            clock=lambda: now,
        )

    def test_actual_aldc_adapter_drives_every_naf_operation_over_asgi_http(self):
        from fastapi.testclient import TestClient

        with TestClient(self.app, base_url="https://naf.integration.test") as client:
            transport = _TestClientNafTransport(client)
            token_provider = _InProcessTokenProvider(self._token())
            adapter = NafAgentFoundationAdapter(
                base_url="https://naf.integration.test",
                audience=AUDIENCE,
                token_provider=token_provider,
                transport=transport,
            )

            created = adapter.create_agent_identity(
                display_name="Integration Agent",
                aldc_subject_ref="aldc://integration/agent/1",
                requested_by="actor://aldc/integration-test",
                idempotency_key="integration-create-1",
                correlation_id="integration-corr-create",
            )
            self.assertTrue(created.agent_id.startswith("naf_agent_"))

            loaded = adapter.get_agent_identity(
                agent_id=created.agent_id,
                correlation_id="integration-corr-read",
            )
            self.assertEqual(loaded.agent_id, created.agent_id)
            self.assertEqual(loaded.display_name, "Integration Agent")

            validation = adapter.validate_specification(
                agent_id=created.agent_id,
                specification={
                    "schema_version": SCHEMA_VERSION,
                    "specification_version": "1.0.0",
                    "mission": "Exercise the ALDC to NAF HTTP boundary",
                    "responsibilities": ["validate integration contract"],
                    "expected_capabilities": ["capability://integration.read"],
                    "behavior": {},
                    "autonomy_limits": {},
                    "input_contract": {"type": "object"},
                    "output_contract": {"type": "object"},
                },
                correlation_id="integration-corr-validate",
            )
            self.assertTrue(validation.valid, validation.errors)

            binding = adapter.register_runtime_binding(
                agent_id=created.agent_id,
                runtime_binding={
                    "implementation_ref": "aldc://integration/build/1",
                    "runtime_type": "external",
                    "implementation_version": "1.0.0",
                    "capabilities": ["capability://integration.read"],
                    "configuration_ref": "config://integration/agent/1",
                },
                idempotency_key="integration-binding-1",
                correlation_id="integration-corr-binding",
            )
            self.assertEqual(binding.agent_id, created.agent_id)
            self.assertEqual(binding.status, "registered")

            evaluation = adapter.request_evaluation(
                agent_id=created.agent_id,
                evaluation={
                    "specification_version": "1.0.0",
                    "evaluation_plan_ref": "aldc://integration/evaluation/1",
                },
                idempotency_key="integration-evaluation-1",
                correlation_id="integration-corr-evaluation",
            )
            self.assertEqual(evaluation.agent_id, created.agent_id)
            self.assertEqual(evaluation.status, "queued")

            self.assertEqual(
                token_provider.audiences,
                [AUDIENCE] * 5,
            )
            self.assertEqual(
                [call[0] for call in transport.calls],
                ["POST", "GET", "POST", "POST", "POST"],
            )
            self.assertTrue(
                all(call[2]["Authorization"].startswith("Bearer ") for call in transport.calls)
            )
            self.assertEqual(
                [call[2]["X-Correlation-ID"] for call in transport.calls],
                [
                    "integration-corr-create",
                    "integration-corr-read",
                    "integration-corr-validate",
                    "integration-corr-binding",
                    "integration-corr-evaluation",
                ],
            )

    def _token(self):
        now = datetime.now(timezone.utc)
        return jwt.encode(
            {
                "iss": ISSUER,
                "aud": AUDIENCE,
                "sub": "service://aldc-integration-test",
                "jti": "aldc-integration-token-1",
                "iat": int((now - timedelta(seconds=5)).timestamp()),
                "exp": int((now + timedelta(minutes=5)).timestamp()),
                "tenant_refs": [TENANT_REF],
                "roles": ["naf.integration.test"],
            },
            self.private_key,
            algorithm="RS256",
        )


if __name__ == "__main__":
    unittest.main()
