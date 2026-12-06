import json
import tempfile
import unittest
from pathlib import Path

from tools.validate_docs import REQUIRED_DOCS, validate_repository


class TestDocumentationValidator(unittest.TestCase):
    def create_repository(self, root):
        (root / "docs").mkdir()
        (root / "glossary").mkdir()

        (root / "README.md").write_text(
            "## नेपाली\n\nनेपाली सामग्री\n\n## English\n\nEnglish content\n",
            encoding="utf-8",
        )
        (root / "CONTRIBUTING.md").write_text(
            "## नेपाली\n\nयोगदान\n\n## English\n\nContributing\n",
            encoding="utf-8",
        )
        (root / "LICENSE").write_text("Test license\n", encoding="utf-8")

        for relative in REQUIRED_DOCS:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(
                "## नेपाली\n\nनेपाली सामग्री\n\n"
                "## English\n\nEnglish content\n",
                encoding="utf-8",
            )

        glossary = {
            "version": "1.0",
            "language_pair": ["en", "ne"],
            "terms": [
                {
                    "id": "api",
                    "en": "API",
                    "ne": "एपीआई",
                    "definition_en": "Software interface.",
                    "definition_ne": "Software interface को अर्थ।",
                }
            ],
        }
        (root / "glossary" / "glossary.json").write_text(
            json.dumps(glossary, ensure_ascii=False),
            encoding="utf-8",
        )

    def test_repository_is_valid(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.create_repository(root)
            self.assertEqual(validate_repository(root), [])

    def test_detects_broken_local_link(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.create_repository(root)
            page = root / "docs" / "index.md"
            page.write_text(
                "## नेपाली\n\n## English\n\n[Missing](missing-page.md)\n",
                encoding="utf-8",
            )
            errors = validate_repository(root)
            self.assertTrue(any("broken local link" in e for e in errors))

    def test_detects_unclosed_code_fence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.create_repository(root)
            page = root / "docs" / "index.md"
            page.write_text(
                "## नेपाली\n\n## English\n\n```python\nprint('hello')\n",
                encoding="utf-8",
            )
            errors = validate_repository(root)
            self.assertTrue(any("unclosed fenced code block" in e for e in errors))

    def test_detects_duplicate_glossary_id(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.create_repository(root)
            glossary_path = root / "glossary" / "glossary.json"
            data = json.loads(glossary_path.read_text(encoding="utf-8"))
            data["terms"].append(dict(data["terms"][0], en="Different term"))
            glossary_path.write_text(
                json.dumps(data, ensure_ascii=False),
                encoding="utf-8",
            )
            errors = validate_repository(root)
            self.assertTrue(any("duplicate id" in e for e in errors))

    def test_actual_project_is_valid(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(validate_repository(root), [])


if __name__ == "__main__":
    unittest.main()
