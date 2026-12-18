from __future__ import annotations

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "naf-fastapi-integration.yml"


class NafFastApiIntegrationWorkflowTests(unittest.TestCase):
    def test_cross_repository_integration_is_manual_only(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("\n  pull_request:", workflow)
        self.assertNotIn("\n  push:", workflow)

    def test_private_naf_checkout_uses_a_dedicated_read_only_secret(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("repository: Napse-Digital/napse-agent-framework", workflow)
        self.assertIn("secrets.NAF_REPOSITORY_READ_TOKEN", workflow)
        self.assertIn("persist-credentials: false", workflow)
        self.assertIn("permissions:", workflow)
        self.assertIn("contents: read", workflow)

    def test_workflow_installs_naf_test_dependencies_and_runs_http_and_contract_integration_tests(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("python -m pip install -e ../napse-agent-framework[test]", workflow)
        self.assertIn(
            "python -m unittest discover -s tests -p 'test_naf_*integration.py' -v",
            workflow,
        )
        self.assertIn("working-directory: ALDC", workflow)


if __name__ == "__main__":
    unittest.main()
