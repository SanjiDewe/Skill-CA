import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_skills.py"
SPEC = importlib.util.spec_from_file_location("validate_skills", SCRIPT)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class FrontmatterTests(unittest.TestCase):
    def test_reads_required_scalar_fields(self):
        parsed = VALIDATOR.parse_frontmatter(
            '---\nname: sample-skill\ndescription: "A useful description for a skill."\n---\n'
        )
        self.assertEqual(parsed["name"], "sample-skill")
        self.assertEqual(parsed["description"], "A useful description for a skill.")

    def test_rejects_missing_closing_delimiter(self):
        self.assertIsNone(VALIDATOR.parse_frontmatter("---\nname: sample-skill\n"))

    def test_rejects_malformed_scalar_line(self):
        self.assertIsNone(VALIDATOR.parse_frontmatter("---\nnot-a-field\n---\n"))


class LocalLinkTests(unittest.TestCase):
    def test_reports_missing_local_reference(self):
        with tempfile.TemporaryDirectory(dir=VALIDATOR.ROOT) as temp_dir:
            source = Path(temp_dir) / "source.md"
            source.write_text("[missing](not-here.md)", encoding="utf-8")
            errors = []
            VALIDATOR.check_local_links(source.read_text(encoding="utf-8"), source, errors)
            self.assertEqual(len(errors), 1)
            self.assertIn("broken local link", errors[0])

    def test_ignores_external_and_fragment_links(self):
        with tempfile.TemporaryDirectory(dir=VALIDATOR.ROOT) as temp_dir:
            source = Path(temp_dir) / "source.md"
            source.write_text(
                "[external](https://example.com) [section](#heading)",
                encoding="utf-8",
            )
            errors = []
            VALIDATOR.check_local_links(source.read_text(encoding="utf-8"), source, errors)
            self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
