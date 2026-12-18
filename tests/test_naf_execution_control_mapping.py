import unittest
from datetime import datetime, timezone

from aldc.adapters.naf import NafProtocolError
from aldc.adapters.naf_execution_control import (
    map_naf_execution_resume_receipt,
    map_naf_quiescence_receipt,
)
from aldc.core import (
    AgentExecutionResumeReceipt,
    AgentQuiescenceReceipt,
)

NOW = "2026-12-18T17:00:00+00:00"
LATER = "2026-12-18T17:00:01+00:00"
AGENT = "naf_agent_" + "a" * 32
TENANT = "tenant://napse/project-alpha"
VERSION = "1.0.0"
VERSION_REF = "github:org/repo@" + "a" * 40
TRANSITION = "aldc://agent-transition/transition-17"


class NafExecutionControlMappingTests(unittest.TestCase):
    def checkpoint(self, **overrides):
        values = {
            "checkpoint_ref": "checkpoint://naf/execution-1/rev-8",
            "execution_ref": "execution://naf/execution-1",
            "agent_id": AGENT,
            "tenant_ref": TENANT,
            "specification_version": VERSION,
            "specification_version_ref": VERSION_REF,
            "checkpoint_format": "naf.execution-checkpoint.v1",
            "checkpoint_digest": "sha256:" + "b" * 64,
            "unresolved_effect_refs": ["invocation://naf/effect-1"],
            "created_at": NOW,
        }
        values.update(overrides)
        return values

    def interruption(self, **overrides):
        values = {
            "checkpoint": self.checkpoint(),
            "reason": "version_transition",
            "interrupted_at": NOW,
        }
        values.update(overrides)
        return values

    def quiescence_payload(self, **overrides):
        values = {
            "agent_id": AGENT,
            "tenant_ref": TENANT,
            "specification_version": VERSION,
            "specification_version_ref": VERSION_REF,
            "transition_ref": TRANSITION,
            "admission_closed": True,
            "observed_running_execution_count": 1,
            "running_execution_count": 0,
            "interruptions": [self.interruption()],
            "completed_at": LATER,
        }
        values.update(overrides)
        return values

    def map_quiescence(self, payload=None, **expected):
        values = {
            "expected_agent_id": AGENT,
            "expected_tenant_ref": TENANT,
            "expected_specification_version": VERSION,
            "expected_specification_version_ref": VERSION_REF,
            "expected_transition_id": TRANSITION,
        }
        values.update(expected)
        return map_naf_quiescence_receipt(payload or self.quiescence_payload(), **values)

    def resume_payload(self, **overrides):
        values = {
            "checkpoint_ref": "checkpoint://naf/execution-1/rev-8",
            "execution_ref": "execution://naf/execution-1",
            "agent_id": AGENT,
            "tenant_ref": TENANT,
            "specification_version": VERSION,
            "specification_version_ref": VERSION_REF,
            "transition_ref": TRANSITION,
            "resumed_at": LATER,
        }
        values.update(overrides)
        return values

    def map_resume(self, payload=None, **expected):
        values = {
            "expected_agent_id": AGENT,
            "expected_tenant_ref": TENANT,
            "expected_specification_version": VERSION,
            "expected_specification_version_ref": VERSION_REF,
            "expected_transition_id": TRANSITION,
        }
        values.update(expected)
        return map_naf_execution_resume_receipt(payload or self.resume_payload(), **values)

    def test_quiescence_receipt_maps_exact_checkpoint_metadata(self):
        receipt = self.map_quiescence()
        self.assertIsInstance(receipt, AgentQuiescenceReceipt)
        self.assertEqual(receipt.agent_id, AGENT)
        self.assertEqual(receipt.source_specification_version, VERSION)
        self.assertEqual(receipt.source_version_ref, VERSION_REF)
        self.assertEqual(receipt.transition_id, TRANSITION)
        self.assertEqual(receipt.checkpoints[0].unresolved_effect_refs, ("invocation://naf/effect-1",))

    def test_quiescence_mapper_rejects_foreign_tenant_even_when_payload_is_self_consistent(self):
        foreign = "tenant://another-project"
        payload = self.quiescence_payload(tenant_ref=foreign)
        checkpoint = self.checkpoint(tenant_ref=foreign)
        payload["interruptions"] = [self.interruption(checkpoint=checkpoint)]
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(payload)

    def test_quiescence_mapper_rejects_wrong_agent_or_transition(self):
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(self.quiescence_payload(agent_id="naf_agent_" + "f" * 32))
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(self.quiescence_payload(transition_ref="aldc://wrong"))

    def test_quiescence_mapper_rejects_same_semantic_version_with_wrong_git_ref(self):
        wrong_ref = "github:org/repo@" + "c" * 40
        payload = self.quiescence_payload()
        checkpoint = self.checkpoint(specification_version_ref=wrong_ref)
        payload["interruptions"] = [self.interruption(checkpoint=checkpoint)]
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(payload)

    def test_quiescence_mapper_rejects_non_quiescent_or_incomplete_receipt(self):
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(self.quiescence_payload(admission_closed=False))
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(self.quiescence_payload(running_execution_count=1))
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(self.quiescence_payload(interruptions=[]))

    def test_quiescence_mapper_rejects_naive_timestamps(self):
        payload = self.quiescence_payload(completed_at="2026-12-18T17:00:01")
        with self.assertRaises(NafProtocolError):
            self.map_quiescence(payload)

    def test_resume_receipt_maps_exact_checkpoint_and_transition(self):
        receipt = self.map_resume()
        self.assertIsInstance(receipt, AgentExecutionResumeReceipt)
        self.assertEqual(receipt.checkpoint_ref, "checkpoint://naf/execution-1/rev-8")
        self.assertEqual(receipt.specification_version, VERSION)
        self.assertEqual(receipt.specification_version_ref, VERSION_REF)
        self.assertEqual(receipt.transition_id, TRANSITION)

    def test_resume_mapper_rejects_foreign_tenant_agent_version_or_transition(self):
        bad_payloads = (
            self.resume_payload(tenant_ref="tenant://another-project"),
            self.resume_payload(agent_id="naf_agent_" + "f" * 32),
            self.resume_payload(specification_version="2.0.0"),
            self.resume_payload(specification_version_ref="github:org/repo@" + "c" * 40),
            self.resume_payload(transition_ref="aldc://wrong"),
        )
        for payload in bad_payloads:
            with self.subTest(payload=payload), self.assertRaises(NafProtocolError):
                self.map_resume(payload)

    def test_resume_mapper_rejects_naive_timestamp(self):
        with self.assertRaises(NafProtocolError):
            self.map_resume(self.resume_payload(resumed_at="2026-12-18T17:00:01"))


if __name__ == "__main__":
    unittest.main()
