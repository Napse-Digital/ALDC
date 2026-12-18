from __future__ import annotations

import json
import unittest

from aldc.adapters.naf import (
    NafAgentFoundationAdapter,
    NafAuthorizationError,
    NafIntegrationIndeterminateError,
    NafProtocolError,
    NafValidationError,
    NafDependencyUnavailableError,
)


class FakeTokenProvider:
    def __init__(self):
        self.calls = []
        self.tokens = ["token-one", "token-two", "token-three", "token-four"]

    def get_access_token(self, *, audience):
        self.calls.append(audience)
        return self.tokens[len(self.calls) - 1]


class FakeResponse:
    def __init__(self, status_code, body):
        self.status_code = status_code
        self.body = json.dumps(body).encode("utf-8")


class FakeTransport:
    def __init__(self, responses=(), error=None):
        self.responses = list(responses)
        self.error = error
        self.calls = []

    def request(self, *, method, url, headers, body, timeout_seconds, max_response_bytes):
        self.calls.append({
            "method": method,
            "url": url,
            "headers": dict(headers),
            "body": body,
            "timeout_seconds": timeout_seconds,
            "max_response_bytes": max_response_bytes,
        })
        if self.error is not None:
            raise self.error
        return self.responses.pop(0)


class NafAgentFoundationAdapterTests(unittest.TestCase):
    def setUp(self):
        self.tokens = FakeTokenProvider()
        self.transport = FakeTransport(responses=[
            FakeResponse(201, {
                "agent_id": "naf_agent_" + "a" * 32,
                "display_name": "Support Agent",
                "created_at": "2026-12-18T12:00:00Z",
                "status": "registered",
                "aldc_subject_ref": "aldc://agent/support",
            }),
            FakeResponse(200, {
                "valid": False,
                "schema_version": "0.1.0",
                "errors": [{"code": "CAPABILITY_UNSUPPORTED", "path": "expected_capabilities"}],
                "warnings": [],
                "supported_capabilities": ["capability://crm.read"],
                "unsupported_capabilities": ["capability://crm.delete"],
            }),
            FakeResponse(201, {
                "runtime_binding_id": "naf_binding_" + "b" * 32,
                "agent_id": "naf_agent_" + "a" * 32,
                "implementation_ref": "aldc://build/123",
                "runtime_type": "external",
                "implementation_version": "1.2.0",
                "capabilities": ["capability://crm.read"],
                "status": "registered",
                "registered_at": "2026-12-18T12:01:00Z",
            }),
            FakeResponse(202, {
                "evaluation_run_id": "evaluation://run/123",
                "agent_id": "naf_agent_" + "a" * 32,
                "status": "queued",
                "started_at": "2026-12-18T12:02:00Z",
                "evidence_refs": [],
            }),
        ])
        self.adapter = NafAgentFoundationAdapter(
            base_url="https://naf.example.test",
            audience="naf-api",
            token_provider=self.tokens,
            transport=self.transport,
            timeout_seconds=4.0,
        )

    def test_create_identity_uses_alcd_subject_and_idempotent_authenticated_request(self):
        identity = self.adapter.create_agent_identity(
            display_name="Support Agent",
            aldc_subject_ref="aldc://agent/support",
            requested_by="actor://service/aldc",
            idempotency_key="create-support-agent-1",
            correlation_id="corr-create-1",
        )
        self.assertEqual(identity.agent_id, "naf_agent_" + "a" * 32)
        call = self.transport.calls[0]
        self.assertEqual(call["method"], "POST")
        self.assertEqual(call["url"], "https://naf.example.test/v1/agents")
        self.assertEqual(call["headers"]["Authorization"], "Bearer token-one")
        self.assertEqual(call["headers"]["Idempotency-Key"], "create-support-agent-1")
        self.assertEqual(call["headers"]["X-Correlation-ID"], "corr-create-1")
        self.assertEqual(json.loads(call["body"])["aldc_subject_ref"], "aldc://agent/support")

    def test_specification_validation_returns_invalid_result_as_data(self):
        self.transport.responses = [self.transport.responses[1]]
        result = self.adapter.validate_specification(
            agent_id="naf_agent_" + "a" * 32,
            specification={
                "schema_version": "0.1.0",
                "specification_version": "1.0.0",
                "mission": "Support customers",
                "responsibilities": ["answer"],
                "expected_capabilities": ["capability://crm.delete"],
                "behavior": {},
                "autonomy_limits": {},
                "input_contract": {},
                "output_contract": {},
            },
            correlation_id="corr-validate-1",
        )
        self.assertFalse(result.valid)
        self.assertEqual(result.unsupported_capabilities, ("capability://crm.delete",))
        call = self.transport.calls[1]
        self.assertEqual(
            call["url"],
            "https://naf.example.test/v1/agents/naf_agent_" + "a" * 32 + "/specifications/validate",
        )
        self.assertEqual(call["headers"]["Authorization"], "Bearer token-two")
        self.assertNotIn("Idempotency-Key", call["headers"])

    def test_runtime_binding_registration_is_exactly_bound_to_naf_agent(self):
        self.transport.responses = [self.transport.responses[2]]
        binding = self.adapter.register_runtime_binding(
            agent_id="naf_agent_" + "a" * 32,
            runtime_binding={
                "implementation_ref": "aldc://build/123",
                "runtime_type": "external",
                "implementation_version": "1.2.0",
                "capabilities": ["capability://crm.read"],
            },
            idempotency_key="binding-1",
            correlation_id="corr-binding-1",
        )
        self.assertEqual(binding.agent_id, "naf_agent_" + "a" * 32)
        call = self.transport.calls[0]
        self.assertEqual(call["headers"]["Authorization"], "Bearer token-three")
        self.assertEqual(call["headers"]["Idempotency-Key"], "binding-1")

    def test_evaluation_request_returns_run_reference_without_qualifying_agent(self):
        self.transport.responses = [self.transport.responses[3]]
        run = self.adapter.request_evaluation(
            agent_id="naf_agent_" + "a" * 32,
            evaluation={
                "specification_version": "1.0.0",
                "evaluation_plan_ref": "aldc://evaluation/support-v1",
            },
            idempotency_key="evaluation-1",
            correlation_id="corr-evaluation-1",
        )
        self.assertEqual(run.status, "queued")
        self.assertEqual(run.evaluation_run_id, "evaluation://run/123")
        call = self.transport.calls[0]
        self.assertEqual(call["headers"]["Authorization"], "Bearer token-four")
        self.assertEqual(call["headers"]["Idempotency-Key"], "evaluation-1")

    def test_token_provider_is_called_for_every_request_not_cached(self):
        self.adapter.create_agent_identity(
            display_name="Support Agent",
            aldc_subject_ref="aldc://agent/support",
            requested_by="actor://service/aldc",
            idempotency_key="create-1",
            correlation_id="corr-1",
        )
        self.adapter.validate_specification(
            agent_id="naf_agent_" + "a" * 32,
            specification={"schema_version": "0.1.0"},
            correlation_id="corr-2",
        )
        self.assertEqual(self.tokens.calls, ["naf-api", "naf-api"])

    def test_unauthorized_response_does_not_echo_bearer_token(self):
        transport = FakeTransport(responses=[FakeResponse(403, {"detail": "token-one is invalid"})])
        adapter = NafAgentFoundationAdapter(
            base_url="https://naf.example.test",
            audience="naf-api",
            token_provider=self.tokens,
            transport=transport,
        )
        with self.assertRaises(NafAuthorizationError) as caught:
            adapter.get_agent_identity(agent_id="naf_agent_" + "a" * 32, correlation_id="corr")
        self.assertNotIn("token-one", str(caught.exception))

    def test_transport_failure_after_effectful_post_is_indeterminate(self):
        transport = FakeTransport(error=TimeoutError("transport timed out"))
        adapter = NafAgentFoundationAdapter(
            base_url="https://naf.example.test",
            audience="naf-api",
            token_provider=self.tokens,
            transport=transport,
        )
        with self.assertRaises(NafIntegrationIndeterminateError) as caught:
            adapter.create_agent_identity(
                display_name="Agent",
                aldc_subject_ref="aldc://agent/1",
                requested_by="actor://service/aldc",
                idempotency_key="identity-1",
                correlation_id="corr-1",
            )
        self.assertEqual(caught.exception.idempotency_key, "identity-1")
        self.assertEqual(caught.exception.correlation_id, "corr-1")
        self.assertNotIn("token-one", str(caught.exception))

    def test_remote_validation_error_is_not_treated_as_indeterminate(self):
        transport = FakeTransport(responses=[FakeResponse(422, {"detail": "invalid contract"})])
        adapter = NafAgentFoundationAdapter(
            base_url="https://naf.example.test",
            audience="naf-api",
            token_provider=self.tokens,
            transport=transport,
        )
        with self.assertRaises(NafValidationError):
            adapter.create_agent_identity(
                display_name="Agent",
                aldc_subject_ref="aldc://agent/1",
                requested_by="actor://service/aldc",
                idempotency_key="identity-1",
                correlation_id="corr-1",
            )

    def test_success_payload_must_match_expected_contract(self):
        transport = FakeTransport(responses=[FakeResponse(201, {"display_name": "Agent"})])
        adapter = NafAgentFoundationAdapter(
            base_url="https://naf.example.test",
            audience="naf-api",
            token_provider=self.tokens,
            transport=transport,
        )
        with self.assertRaises(NafProtocolError):
            adapter.create_agent_identity(
                display_name="Agent",
                aldc_subject_ref="aldc://agent/1",
                requested_by="actor://service/aldc",
                idempotency_key="identity-1",
                correlation_id="corr-1",
            )

    def test_get_identity_uses_correlation_and_validates_payload(self):
        self.transport.responses = [self.transport.responses[0]]
        identity = self.adapter.get_agent_identity(
            agent_id="naf_agent_" + "a" * 32,
            correlation_id="corr-get-1",
        )
        self.assertEqual(identity.agent_id, "naf_agent_" + "a" * 32)
        call = self.transport.calls[0]
        self.assertEqual(call["method"], "GET")
        self.assertEqual(
            call["url"], "https://naf.example.test/v1/agents/" + "naf_agent_" + "a" * 32
        )
        self.assertEqual(call["headers"]["X-Correlation-ID"], "corr-get-1")
        self.assertNotIn("Idempotency-Key", call["headers"])

    def test_redirect_on_mutating_post_is_indeterminate_and_not_followed(self):
        transport = FakeTransport(responses=[FakeResponse(302, {})])
        adapter = NafAgentFoundationAdapter(
            base_url="https://naf.example.test",
            audience="naf-api",
            token_provider=self.tokens,
            transport=transport,
        )
        with self.assertRaises(NafIntegrationIndeterminateError) as caught:
            adapter.register_runtime_binding(
                agent_id="naf_agent_" + "a" * 32,
                runtime_binding={"implementation_ref": "aldc://build/1"},
                idempotency_key="binding-redirect-1",
                correlation_id="corr-redirect-1",
            )
        self.assertEqual(caught.exception.idempotency_key, "binding-redirect-1")
        self.assertEqual(len(transport.calls), 1)

    def test_token_provider_failure_does_not_echo_provider_error(self):
        class BrokenProvider:
            def get_access_token(self, *, audience):
                raise RuntimeError("access token secret-token-value")

        adapter = NafAgentFoundationAdapter(
            base_url="https://naf.example.test",
            audience="naf-api",
            token_provider=BrokenProvider(),
            transport=self.transport,
        )
        with self.assertRaises(NafDependencyUnavailableError) as caught:
            adapter.get_agent_identity(
                agent_id="naf_agent_" + "a" * 32,
                correlation_id="corr-provider-error",
            )
        self.assertNotIn("secret-token-value", str(caught.exception))
        self.assertEqual(self.transport.calls, [])

    def test_base_url_requires_https_and_bounded_configuration(self):
        for base_url in ("http://naf.example.test", "https://user:pass@naf.example.test"):
            with self.subTest(base_url=base_url), self.assertRaises(ValueError):
                NafAgentFoundationAdapter(
                    base_url=base_url,
                    audience="naf-api",
                    token_provider=self.tokens,
                    transport=self.transport,
                )


if __name__ == "__main__":
    unittest.main()
