from __future__ import annotations

from datetime import datetime, timedelta, timezone
import unittest

from aldc.adapters.naf_execution_control import (
    map_naf_execution_resume_receipt,
    map_naf_quiescence_receipt,
)

try:
    from naf.execution_control import (
        AgentExecutionInterruption,
        AgentInterruptionReason,
        AgentInterruptionReceipt,
        ExecutionCheckpoint,
        ExecutionResumeReceipt,
    )
    NAF_CONTROL_AVAILABLE = True
    NAF_CONTROL_IMPORT_ERROR = None
except ModuleNotFoundError as exc:
    NAF_CONTROL_AVAILABLE = False
    NAF_CONTROL_IMPORT_ERROR = str(exc)


NOW = datetime(2026, 12, 18, 17, 0, tzinfo=timezone.utc)
AGENT = "naf_agent_" + "a" * 32
TENANT = "tenant://napse/project-alpha"
SPECIFICATION_VERSION = "1.0.0"
SPECIFICATION_VERSION_REF = "github:Napse-Digital/Alpha@" + "c" * 40
TRANSITION = "aldc://agent-transition/transition-17"


@unittest.skipUnless(
    NAF_CONTROL_AVAILABLE,
    "install NAF from the matching version-transition branch to run the cross-repository contract test",
)
class NafExecutionControlContractIntegrationTests(unittest.TestCase):
    """Verify that NAF's real value-object serializers map into ALDC's domain."""

    def checkpoint(self):
        return ExecutionCheckpoint(
            checkpoint_ref="checkpoint://naf/execution-1/rev-8",
            execution_ref="execution://naf/execution-1",
            agent_id=AGENT,
            tenant_ref=TENANT,
            specification_version=SPECIFICATION_VERSION,
            specification_version_ref=SPECIFICATION_VERSION_REF,
            checkpoint_format="naf.execution-checkpoint.v1",
            checkpoint_digest="sha256:" + "b" * 64,
            unresolved_effect_refs=("invocation://naf/effect-1",),
            created_at=NOW,
        )

    def test_naf_quiescence_receipt_serializes_and_maps_to_aldc_domain(self):
        checkpoint = self.checkpoint()
        interruption = AgentExecutionInterruption(
            checkpoint=checkpoint,
            reason=AgentInterruptionReason.VERSION_TRANSITION,
            interrupted_at=NOW + timedelta(milliseconds=250),
        )
        naf_receipt = AgentInterruptionReceipt(
            agent_id=AGENT,
            tenant_ref=TENANT,
            specification_version=SPECIFICATION_VERSION,
            specification_version_ref=SPECIFICATION_VERSION_REF,
            transition_ref=TRANSITION,
            admission_closed=True,
            observed_running_execution_count=1,
            running_execution_count=0,
            interruptions=(interruption,),
            completed_at=NOW + timedelta(seconds=1),
        )

        aldc_receipt = map_naf_quiescence_receipt(
            naf_receipt.to_dict(),
            expected_agent_id=AGENT,
            expected_tenant_ref=TENANT,
            expected_specification_version=SPECIFICATION_VERSION,
            expected_specification_version_ref=SPECIFICATION_VERSION_REF,
            expected_transition_id=TRANSITION,
        )

        self.assertEqual(aldc_receipt.agent_id, naf_receipt.agent_id)
        self.assertEqual(aldc_receipt.source_specification_version, SPECIFICATION_VERSION)
        self.assertEqual(aldc_receipt.source_version_ref, SPECIFICATION_VERSION_REF)
        self.assertEqual(aldc_receipt.checkpoints[0].checkpoint_ref, checkpoint.checkpoint_ref)
        self.assertEqual(aldc_receipt.checkpoints[0].created_at, checkpoint.created_at)
        self.assertEqual(aldc_receipt.checkpoints[0].interrupted_at, interruption.interrupted_at)
        self.assertEqual(
            aldc_receipt.checkpoints[0].unresolved_effect_refs,
            checkpoint.unresolved_effect_refs,
        )

    def test_naf_resume_receipt_serializes_and_maps_to_aldc_domain(self):
        checkpoint = self.checkpoint()
        naf_receipt = ExecutionResumeReceipt(
            checkpoint_ref=checkpoint.checkpoint_ref,
            execution_ref=checkpoint.execution_ref,
            agent_id=AGENT,
            tenant_ref=TENANT,
            specification_version=SPECIFICATION_VERSION,
            specification_version_ref=SPECIFICATION_VERSION_REF,
            transition_ref=TRANSITION,
            resumed_at=NOW + timedelta(seconds=5),
        )

        aldc_receipt = map_naf_execution_resume_receipt(
            naf_receipt.to_dict(),
            expected_agent_id=AGENT,
            expected_tenant_ref=TENANT,
            expected_specification_version=SPECIFICATION_VERSION,
            expected_specification_version_ref=SPECIFICATION_VERSION_REF,
            expected_transition_id=TRANSITION,
        )

        self.assertEqual(aldc_receipt.checkpoint_ref, checkpoint.checkpoint_ref)
        self.assertEqual(aldc_receipt.execution_ref, checkpoint.execution_ref)
        self.assertEqual(aldc_receipt.tenant_ref, TENANT)
        self.assertEqual(aldc_receipt.specification_version, SPECIFICATION_VERSION)
        self.assertEqual(aldc_receipt.specification_version_ref, SPECIFICATION_VERSION_REF)
        self.assertEqual(aldc_receipt.transition_id, TRANSITION)


if __name__ == "__main__":
    unittest.main()
