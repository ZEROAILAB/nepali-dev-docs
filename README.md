# Nepali Dev Docs | नेपाली विकास दस्तावेज

**Bilingual, open documentation for developers in Nepal.**

नेपाली तथा अंग्रेजी भाषामा विकासकर्ता, विद्यार्थी र खुला स्रोत योगदानकर्ताका लागि व्यावहारिक प्राविधिक दस्तावेज।

Maintained by [ZEROAILAB](https://github.com/ZEROAILAB).

## नेपाली

Nepali Dev Docs को उद्देश्य नेपाली भाषामा प्राविधिक ज्ञान सिक्न, बुझ्न र बाँड्न सजिलो बनाउनु हो।

यस परियोजनामा Python, Git, GitHub, Unicode, API, JSON, खुला स्रोत र प्राविधिक शब्दावलीसम्बन्धी मार्गदर्शन समावेश छन्।

यो समुदायबाट विकास गरिने दस्तावेज परियोजना हो। यसलाई सरकारी वा आधिकारिक शैक्षिक संस्थाको सामग्रीका रूपमा प्रस्तुत गरिएको छैन।

## English

Nepali Dev Docs is a community-maintained, bilingual technical handbook for developers, students and open-source contributors.

The first release covers Python setup, Git and GitHub, Nepali Unicode, API fundamentals, open-source contribution and a Nepali-English technical glossary.

This repository contains educational documentation and lightweight documentation-quality tools. It is not an official government or educational institution resource.

## Start here

1. [Documentation home](docs/index.md)
2. [Python environment setup](docs/python-setup.md)
3. [Git and GitHub](docs/git-github.md)
4. [Nepali Unicode](docs/nepali-unicode.md)
5. [API and JSON basics](docs/api-basics.md)
6. [Open-source handbook](docs/open-source.md)
7. [Documentation style guide](docs/style-guide.md)
8. [Technical glossary](docs/glossary.md)

## Repository structure

```text
nepali-dev-docs/
├── docs/
├── glossary/
├── tools/
├── tests/
└── .github/
    └── workflows/
```

## Validate the documentation

Python 3 is required. No third-party packages are needed.

```bash
python tools/validate_docs.py
python -m unittest discover -s tests -v
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes.

## License

This repository is released under the MIT License. See [LICENSE](LICENSE).
