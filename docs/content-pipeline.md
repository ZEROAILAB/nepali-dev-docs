# Documentation content pipeline

## नेपाली

यो repository Markdown प्राविधिक सामग्री र सानो जाँच उपकरणहरूको संग्रह हो। जाँच उपकरणले केही संरचना र लिंक नियमहरू मात्र हेर्छ; यसले तथ्य, अनुवाद, पहुँचयोग्यता वा बाह्य वेबसाइटको अवस्था प्रमाणित गर्दैन। योगदान गर्दा शैली निर्देशिका र glossary हेर्नुहोस्, उदाहरण तथा स्रोत जाँच्नुहोस्, र नेपाली तथा अंग्रेजी शब्दावलीको अर्थ मिलाउनुहोस्।

## English

This repository is a collection of Markdown learning materials and a small validation tool, not a generated documentation platform. The current workflow validates selected file presence and content rules; it does not build or deploy a website.

```mermaid
flowchart LR
  A[Contributor edits Markdown] --> G[Review terminology and examples]
  G --> L[Check links, headings, and bilingual labels]
  L --> V[tools/validate_docs.py]
  V -->|passes checks| R[Review and merge]
  V -->|errors| A
```

Before contributing, inspect `docs/style-guide.md`, `docs/glossary.md`, and `CONTRIBUTING.md`. Technical examples should state Python or tool versions where behavior changes by version, avoid fabricated command output, and link to primary documentation. A Nepali translation should preserve the technical meaning; note terms that do not have a settled translation rather than forcing a literal gloss.

The validator is a quality gate for its implemented rules, not a proof of technical correctness, translation quality, accessibility, or link availability. Review code samples by reasoning from the cited software version and, where needed, running them in the documented environment.

## Maintenance notes

- Keep generated environments and caches out of version control; the repository currently has a tracked `.venv` tree in its default-branch history that should be reviewed separately.
- Preserve learner-facing explanations and attribution when reorganizing pages.
- Cite the source and license for diagrams, screenshots, and adapted educational content.
- A documentation page about a tool should distinguish a working example from pseudocode.
