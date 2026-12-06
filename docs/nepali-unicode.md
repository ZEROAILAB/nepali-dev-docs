# Nepali Unicode and Devanagari | नेपाली युनिकोड

## नेपाली

Unicode ले विभिन्न भाषाका अक्षर र संकेतलाई साझा character encoding प्रणालीमा प्रतिनिधित्व गर्न मद्दत गर्छ।

नेपाली लेख्दा Devanagari लिपिका अक्षर, मात्रा, विरामचिह्न र अन्य combining marks प्रयोग हुन्छन्।

### १. Unicode र UTF-8

Unicode ले character को पहिचानका लागि code point परिभाषित गर्छ। UTF-8 ती character लाई byte मा encode गर्ने तरिका हो।

Python मा:

```python
text = "नमस्ते नेपाल"
print(text)
print(text.encode("utf-8"))
```

UTF-8 byte लाई text मा फिर्ता बदल्न:

```python
encoded = text.encode("utf-8")
decoded = encoded.decode("utf-8")

print(decoded)
```

### २. Unicode normalization

एउटै जस्तो देखिने text फरक code-point sequence बाट बनेको हुन सक्छ। Unicode normalization ले त्यस्ता representation लाई निश्चित normalization form अनुसार रूपान्तरण गर्छ।

```python
import unicodedata

text = "नेपाली"
normalized = unicodedata.normalize("NFC", text)

print(normalized)
```

NFC र NFD सामान्य normalization forms हुन्। NFKC र NFKD ले compatibility equivalence पनि समेट्छन्। कुन form प्रयोग गर्ने भन्ने कुरा आफ्नो कामको आवश्यकताअनुसार निर्धारण गर्नुपर्छ।

### ३. Text सुरक्षित राख्ने

- मूल user input आवश्यक परे जस्ताको तस्तै सुरक्षित राख्नुहोस्।
- खोज वा तुलना गर्दा normalization आवश्यक छ कि छैन जाँच गर्नुहोस्।
- मात्रा, चन्द्रबिन्दु, अनुस्वार, हलन्त वा संयुक्ताक्षर हटाउने काम जथाभावी नगर्नुहोस्।
- Unicode character लाई एउटा अक्षर बराबर एउटा code point भनेर नमान्नुहोस्।
- देखिने अक्षरको संख्या र string को code-point length फरक हुन सक्छ।

### ४. Code-point जाँच गर्ने

```python
for character in "नेपाल":
    print(character, hex(ord(character)))
```

यो उदाहरणले प्रत्येक Python character को code point देखाउँछ। जटिल combining sequence लाई प्रयोगकर्ताले देख्ने अक्षरका रूपमा गन्ने पूर्ण तरिका भने होइन।

## English

Unicode provides a universal way to identify characters across writing systems. UTF-8 is a variable-width encoding that represents Unicode code points as bytes.

### Normalization

Two strings that look equivalent can use different underlying code-point sequences. Python's `unicodedata.normalize()` supports NFC, NFD, NFKC and NFKD.

Choose a normalization form based on the task. NFC is often a practical choice for normalized text comparison, but it should not replace preserving original user input where exact representation matters.

### Important distinctions

- A Unicode code point is not necessarily a user-perceived character.
- UTF-8 bytes are not the same as Python string length.
- Devanagari vowel signs and combining marks matter.
- Avoid deleting marks or applying compatibility normalization without understanding the consequences.

### Further reading

- [Python Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
- [Python unicodedata](https://docs.python.org/3/library/unicodedata.html)
- [The Unicode Standard](https://www.unicode.org/standard/standard.html)
