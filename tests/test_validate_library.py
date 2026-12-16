import tempfile
import unittest
from pathlib import Path

from scripts.validate_library import frontmatter, validate_repository, validate_governance_contracts


class FrontmatterTests(unittest.TestCase):
    def test_reads_nested_invocation_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "SKILL.md"
            path.write_text(
                '---\nname: example\ndescription: "A useful skill"\nmetadata:\n  invocation: explicit\n---\n',
                encoding="utf-8",
            )
            values, errors = frontmatter(path)
            self.assertEqual(errors, [])
            self.assertEqual(values["name"], "example")
            self.assertEqual(values["metadata.invocation"], "explicit")


class RepositoryValidationTests(unittest.TestCase):
    def test_detects_duplicate_frontmatter_keys(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "SKILL.md"
            path.write_text(
                """---
name: example
metadata:
  invocation: explicit
metadata:
  invocation: implicit
---
""",
                encoding="utf-8",
            )
            _, errors = frontmatter(path)
            self.assertTrue(any("duplicate frontmatter key metadata" in error for error in errors))

    def test_valid_minimal_repository(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "skills" / "example").mkdir(parents=True)
            (root / "prompts" / "sldc").mkdir(parents=True)
            (root / "prompts" / "aldc").mkdir(parents=True)
            (root / "skills" / "example" / "SKILL.md").write_text(
                '---\nname: example\ndescription: "Example procedure"\nmetadata:\n  invocation: implicit\n---\n',
                encoding="utf-8",
            )
            (root / "prompts" / "sldc" / "01-test.md").write_text(
                '---\nid: sldc-test\nversion: 1.0.0\nstatus: proposed\nowner: test\npurpose: test\ntrigger: test\n---\n',
                encoding="utf-8",
            )
            (root / "skills" / "README.md").write_text("[example](example/SKILL.md)", encoding="utf-8")
            (root / "prompts" / "README.md").write_text("[test](sldc/01-test.md)", encoding="utf-8")
            (root / "README.md").write_text(
                "[skill](skills/example/SKILL.md) [prompt](prompts/sldc/01-test.md)",
                encoding="utf-8",
            )
            self.assertEqual(validate_repository(root), [])

    def test_detects_missing_invocation_metadata_and_catalog_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "skills" / "example").mkdir(parents=True)
            (root / "prompts" / "sldc").mkdir(parents=True)
            (root / "prompts" / "aldc").mkdir(parents=True)
            (root / "skills" / "example" / "SKILL.md").write_text(
                '---\nname: example\ndescription: "Example procedure"\n---\n',
                encoding="utf-8",
            )
            (root / "skills" / "README.md").write_text("", encoding="utf-8")
            (root / "prompts" / "README.md").write_text("", encoding="utf-8")
            (root / "README.md").write_text("", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("metadata.invocation" in error for error in errors))
            self.assertTrue(any("missing catalog link" in error for error in errors))




class GovernanceContractValidationTests(unittest.TestCase):
    def _write_contract(self, root: Path, *, status: str = "proposed",
                        owner: str = "pending-designation",
                        approver: str = "pending-designation",
                        approval_record: str = "null",
                        omit_section: str | None = None) -> Path:
        directory = root / "governance" / "napse"
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / "identity.md"
        sections = [
            "## Purpose", "## Scope and exclusions", "## Normative requirements",
            "## Actors and trust boundaries", "## Threats and failure modes",
            "## Enforcement", "## Evidence and conformance tests", "## Exceptions",
            "## Compatibility and migration", "## Change log",
        ]
        body = "\\n\\n".join(section for section in sections if section != omit_section)
        path.write_text(
            f"""---
id: NAPSE-IAM-001
version: 0.1.0
status: {status}
owner: {owner}
approver: {approver}
scope: "Napse systems"
consumers: "services and agents"
effective_date: 2026-12-16
approval_record: {approval_record}
---

{body}
""",
            encoding="utf-8",
        )
        return path

    def test_accepts_complete_proposed_contract(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write_contract(root)
            self.assertEqual(validate_governance_contracts(root), [])

    def test_rejects_contract_missing_normative_section(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write_contract(root, omit_section="## Enforcement")
            errors = validate_governance_contracts(root)
            self.assertTrue(any("missing required section ## Enforcement" in e for e in errors))

    def test_approved_contract_requires_named_authority_and_record(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write_contract(root, status="approved")
            errors = validate_governance_contracts(root)
            self.assertTrue(any("approved contract requires valid owner" in e for e in errors))
            self.assertTrue(any("approved contract requires valid approver" in e for e in errors))
            self.assertTrue(any("approved contract requires valid approval_record" in e for e in errors))
\n\nif __name__ == "__main__":
    unittest.main()
