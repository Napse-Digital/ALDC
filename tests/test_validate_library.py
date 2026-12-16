import tempfile
import unittest
from pathlib import Path

from scripts.validate_library import frontmatter, validate_repository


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


if __name__ == "__main__":
    unittest.main()
