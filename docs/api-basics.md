# API, HTTP and JSON Basics | API, HTTP र JSON

## नेपाली

API भनेको दुई software प्रणालीबीच data वा functionality आदानप्रदान गर्न प्रयोग हुने interface हो।

Web API ले सामान्यतया HTTP request र response प्रयोग गर्छ।

### १. HTTP method

| Method | सामान्य उद्देश्य |
|---|---|
| GET | Data पढ्ने |
| POST | नयाँ resource पठाउने वा प्रक्रिया सुरु गर्ने |
| PUT | Resource पूर्ण रूपमा बदल्ने |
| PATCH | Resource को केही भाग बदल्ने |
| DELETE | Resource हटाउने |

वास्तविक API ले method को व्यवहार आफ्नो documentation मा स्पष्ट गर्नुपर्छ।

### २. HTTP status code

| Code | सामान्य अर्थ |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 429 | Too Many Requests |
| 500 | Internal Server Error |

Status code मात्र हेरेर सबै समस्या बुझिँदैन। Response body र API documentation पनि जाँच गर्नुहोस्।

### ३. JSON

JSON एउटा text-based data interchange format हो।

```json
{
  "name": "Nepal",
  "language": "Nepali",
  "active": true,
  "population": null
}
```

Python मा JSON पढ्न:

```python
import json

payload = '{"name": "Nepal", "active": true}'
data = json.loads(payload)

print(data["name"])
```

Python object लाई JSON string मा बदल्न:

```python
result = json.dumps(data, ensure_ascii=False, indent=2)
print(result)
```

`ensure_ascii=False` ले नेपाली अक्षरलाई output मा पढ्न सकिने रूपमा राख्न मद्दत गर्छ।

### ४. API key सुरक्षित राख्ने

- API key लाई source code मा लेखेर commit नगर्नुहोस्।
- Environment variable वा सुरक्षित secret manager प्रयोग गर्नुहोस्।
- आवश्यक न्यूनतम permission मात्र दिनुहोस्।
- सार्वजनिक repository मा `.env` file नराख्नुहोस्।
- API provider को rate limit र terms पालना गर्नुहोस्।

## English

An API defines how software components exchange information or request functionality. Web APIs commonly use HTTP requests and responses.

### A basic request example

```bash
curl -i https://api.example.com/v1/items
```

This is a placeholder URL. Replace it with an endpoint documented by the API provider. Do not send credentials to an endpoint you have not verified.

### JSON in Python

The standard library includes the `json` module:

```python
import json

data = {"language": "Nepali"}
text = json.dumps(data, ensure_ascii=False)
restored = json.loads(text)
```

### Authentication and authorization

Authentication checks who or what is making a request. Authorization determines what that identity is allowed to do.

Keep tokens secret, use HTTPS for sensitive requests and follow the provider's authentication instructions.

### Further reading

- [HTTP methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)
- [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)
- [JSON, RFC 8259](https://www.rfc-editor.org/rfc/rfc8259)
