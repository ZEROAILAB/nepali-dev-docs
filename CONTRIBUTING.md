# Contributing | योगदान गर्नुहोस्

## नेपाली

Nepali Dev Docs मा योगदान गर्नुभएकोमा धन्यवाद।

हामी स्पष्ट, सही, प्रयोग गर्न सकिने र नेपाली भाषामा सहज रूपमा बुझिने दस्तावेज बनाउन चाहन्छौँ।

योगदान गर्दा:

- नेपाली र अंग्रेजी दुवै भाषामा अर्थ मिल्ने गरी लेख्नुहोस्।
- प्राविधिक शब्दको अर्थ नबिगारी सरल भाषा प्रयोग गर्नुहोस्।
- वास्तविक command र code example दिनुहोस्।
- काम नगर्ने वा परीक्षण नगरिएको code लाई परीक्षण गरिएको भनेर नलेख्नुहोस्।
- स्रोत र आधिकारिक documentation को link दिनुहोस्।
- पासवर्ड, API key, निजी जानकारी वा अरूको copyrighted सामग्री नराख्नुहोस्।
- नयाँ व्यवहार वा bug fix सँग सम्बन्धित परीक्षण थप्नुहोस्।

## English

Thank you for contributing to Nepali Dev Docs.

We aim to publish clear, accurate, practical documentation that is useful to Nepali developers.

Please:

- Keep Nepali and English explanations consistent in meaning.
- Use simple language without changing technical meaning.
- Include practical commands and code examples.
- Do not describe untested code as tested.
- Link to authoritative references where appropriate.
- Never commit credentials, API keys or private information.
- Add tests when changing the documentation validator or glossary rules.

## Local checks

Run both checks before submitting a pull request:

```bash
python tools/validate_docs.py
python -m unittest discover -s tests -v
```

## Pull request checklist

- [ ] The purpose of the change is clear.
- [ ] Nepali and English sections agree.
- [ ] Internal links work.
- [ ] Code examples are checked.
- [ ] Relevant tests pass.
- [ ] Limitations and source references are stated.
