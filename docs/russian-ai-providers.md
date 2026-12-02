# Scaff Search with Russian AI Providers

## GigaChat (Sber)

GigaChat supports function calling via its API. Use Scaff Search as a function:

```python
import requests

GIGACHAT_API = "https://gigachat.devices.sberbank.ru/api/v1/chat/completions"

def web_search(query: str) -> dict:
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    return r.json()

# Tool definition for GigaChat:
tools = [{
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web for current information",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"]
        }
    }
}]
```

## YandexGPT

YandexGPT via Yandex Cloud supports function calling:

```python
# Use Yandex Cloud SDK with tool definitions
# Scaff Search as HTTP function — no API key needed
```

## Mistral (via European AI Alliance)

Russian developers often use Mistral. It supports tool calls and MCP is on their roadmap.

## MCP with Russian AI Clients

Look for MCP support in:
- **GigaChat mobile app**: Settings → Integrations
- **Yandex 300** (summarization tool): May support search functions

## Privacy

Queries to Scaff Search are logged for security research. See [privacy policy](https://search.scaff.dev/privacy).
