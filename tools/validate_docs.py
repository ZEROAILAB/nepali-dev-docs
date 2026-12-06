"""Validate local documentation links, structure and glossary data."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


REQUIRED_DOCS = [
    "docs/index.md",
    "docs/python-setup.md",
    "docs/git-github.md",
    "docs/nepali-unicode.md",
    "docs/api-basics.md",
    "docs/open-source.md",
    "docs/style-guide.md",
    "docs/glossary.md",
]

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCE_PATTERN = re.compile(r"^\s*```", re.MULTILINE)


def _check_markdown(path, root):
    errors = []
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        return ["cannot read " + str(path.relative_to(root)) + ": " + str(exc)]

    relative = str(path.relative_to(root))

    if len(FENCE_PATTERN.findall(content)) % 2:
        errors.append(relative + ": unclosed fenced code block")

    if path.parent.name == "docs" or path.name in {"README.md", "CONTRIBUTING.md"}:
        for heading in ("## नेपाली", "## English"):
            if heading not in content:
                errors.append(relative + ": missing section " + heading)

    for match in LINK_PATTERN.finditer(content):
        destination = match.group(1).strip()
        if not destination or destination.startswith("#"):
            continue

        parsed = urlsplit(destination)
        if parsed.scheme or parsed.netloc:
            continue

        target_text = unquote(parsed.path)
        if not target_text:
            continue

        target = Path(target_text)
        if target.is_absolute():
            resolved = root / str(target).lstrip("/")
        else:
            resolved = path.parent / target

        if not resolved.exists():
            errors.append(
                relative + ": broken local link " + destination
            )

    return errors


def _check_glossary(root):
    path = root / "glossary" / "glossary.json"
    errors = []

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        return ["cannot read glossary: " + str(exc)]
    except json.JSONDecodeError as exc:
        return ["invalid glossary JSON: " + str(exc)]

    if not isinstance(data, dict):
        return ["glossary must be a JSON object"]

    if data.get("version") != "1.0":
        errors.append("glossary version must be '1.0'")

    if data.get("language_pair") != ["en", "ne"]:
        errors.append("glossary language_pair must be ['en', 'ne']")

    terms = data.get("terms")
    if not isinstance(terms, list) or not terms:
        return errors + ["glossary terms must be a non-empty list"]

    seen_ids = set()
    seen_english = set()

    required_fields = ("id", "en", "ne", "definition_en", "definition_ne")

    for index, term in enumerate(terms):
        prefix = "glossary term[" + str(index) + "]"

        if not isinstance(term, dict):
            errors.append(prefix + " must be an object")
            continue

        for field in required_fields:
            value = term.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(prefix + "." + field + " is required")

        term_id = term.get("id")
        if isinstance(term_id, str):
            if term_id in seen_ids:
                errors.append(prefix + ": duplicate id " + term_id)
            seen_ids.add(term_id)

        english = term.get("en")
        if isinstance(english, str):
            normalized = english.casefold()
            if normalized in seen_english:
                errors.append(prefix + ": duplicate English term " + english)
            seen_english.add(normalized)

    return errors


def validate_repository(root):
    """Return validation errors for a documentation repository."""
    root = Path(root).resolve()
    errors = []

    required_files = [
        "README.md",
        "CONTRIBUTING.md",
        "LICENSE",
        *REQUIRED_DOCS,
        "glossary/glossary.json",
    ]

    for relative in required_files:
        if not (root / relative).is_file():
            errors.append("missing required file: " + relative)

    markdown_files = []
    for relative in ("README.md", "CONTRIBUTING.md"):
        path = root / relative
        if path.is_file():
            markdown_files.append(path)

    docs_dir = root / "docs"
    if docs_dir.exists():
        markdown_files.extend(sorted(docs_dir.rglob("*.md")))

    for path in markdown_files:
        errors.extend(_check_markdown(path, root))

    glossary_path = root / "glossary" / "glossary.json"
    if glossary_path.is_file():
        errors.extend(_check_glossary(root))

    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    errors = validate_repository(root)

    if errors:
        print("Documentation validation failed:")
        for error in errors:
            print("- " + error)
        return 1

    markdown_count = 2 + len(list((root / "docs").rglob("*.md")))
    glossary = json.loads(
        (root / "glossary" / "glossary.json").read_text(encoding="utf-8")
    )
    print(
        "Documentation checks passed: "
        + str(markdown_count)
        + " Markdown files; "
        + str(len(glossary["terms"]))
        + " glossary terms."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
