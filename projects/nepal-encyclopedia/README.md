# ZERO Nepal Encyclopedia

**नेपाली नाम:** शून्य नेपाल विश्वकोश
**Steward:** ZERO AI Lab
**Status:** Foundation / design phase

## Mission

Preserve, organize, verify and make Nepal's knowledge accessible to everyone. Build a multilingual knowledge platform documenting Nepal's history, geography, languages, culture, philosophy, science, society and living heritage. This is both a public knowledge resource and a carefully governed knowledge layer for ZERO AI.

This is not an AI-generated facts website. It is a curated knowledge infrastructure with transparent sourcing, editorial review, provenance, rights metadata and community participation.

## Twelve knowledge divisions

| ID | Division | Scope |
|---|---|---|
| 01 | History & Civilization | Historical periods, archaeology, political and social history |
| 02 | Geography & Nature | Geography, geology, climate, ecosystems and biodiversity |
| 03 | Languages & Literature | Languages, scripts, linguistics, oral and written literature |
| 04 | Culture & Traditions | Festivals, customs, foodways, music, dance and practices |
| 05 | Art & Architecture | Built heritage, sculpture, painting, crafts and design |
| 06 | Philosophy & Knowledge | Philosophical traditions, intellectual history and knowledge systems |
| 07 | Agriculture & Indigenous Science | Farming, water systems, technologies and community knowledge |
| 08 | Politics & Governance | Constitutions, institutions, public administration, law and policy |
| 09 | Science & Education | Scientific work, education, research and innovation |
| 10 | Economy & Trade | Economic history, commerce, industries, labor and development |
| 11 | People & Biographies | Documented biographies, with safeguards for living people |
| 12 | Oral & Living Heritage | Community histories, interviews and living knowledge |

Divisions are navigational categories, not rigid silos. Articles may be cross-listed.

## Product principles

1. Evidence before eloquence: every factual article identifies its sources.
2. Provenance: record creator, publication date, access date and rights.
3. Plurality: represent communities and perspectives without presenting one account as universal.
4. Language dignity: preserve original-language names and meaning in translation.
5. Community consent: sensitive, sacred or collectively held knowledge requires consultation and permission.
6. Editorial independence: sponsorship or political influence must not determine conclusions.
7. Visible uncertainty: distinguish facts, interpretations, contested claims and unknowns.
8. Corrections: preserve revision history and explain material changes.
9. AI is an assistant, not an authority: it cannot approve its own claims.
10. Open where lawful: respect copyright, licences and community protocols.

## Article lifecycle

`proposed` → `draft` → `in_review` → `published` → `needs_update` → `archived`

Only authorized human editors can publish. Published articles require accountable review and source records for factual claims.

## Initial MVP

- Public catalogue with 12 divisions
- Nepali and English interface foundations
- Structured article and source metadata
- Search by title, topic, place, person and language
- Article pages with citations and revision history
- Editorial review and community submission workflows
- Later: multilingual retrieval and grounded ZERO AI answers

Do not promise a fixed article count until source acquisition, rights review and editorial capacity are established. Quality and traceability come first.

## Proposed technical direction

- Markdown article prose; JSON structured metadata
- Versioned JSON Schema
- PostgreSQL canonical records; object storage for permitted media
- PostgreSQL full-text search initially
- Explicit entity and relationship records for a gradual knowledge graph
- Versioned REST API; public read-only endpoints first
- Accessible, mobile-first frontend with Unicode support
- RAG over published, rights-cleared content only; cite sources and abstain when evidence is insufficient

These are proposals, not claims of a deployed system.

## Project files

- `schemas/article.schema.json` — canonical article contract
- `taxonomy/divisions.json` — twelve top-level divisions
- `templates/article-template.md` — contributor template
- `docs/editorial-policy.md` — sourcing, review and safeguards

## First milestone

Establish the schema, taxonomy, editorial policy and contributor template. Next: source registry, sample articles with verified citations, validation tooling, API and public portal.

## Contributing

Do not submit unsourced AI-generated articles as facts. Include citations, source dates, rights information and relevant community permissions.

**ZERO AI Lab · Kathmandu, Nepal**
*Preserving knowledge. Connecting generations.*
