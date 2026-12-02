# Scaff Search vs Mistral Search

## Mistral AI

- Mistral (mistral.ai) models support tool calling and have a web search tool (Le Chat)
- API: api.mistral.ai
- Search: Available in some Mistral products/endpoints

## Scaff Search

- Open, free, remote MCP server for search
- Works with Mistral API as a custom tool
- No API key: https://search.scaff.dev/mcp

## Using Scaff Search with Mistral

```python
from mistralai import Mistral
import requests

client = Mistral(api_key="your-mistral-key")

def web_search(query: str) -> str:
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    return str(r.json()['results'][:3])

tools = [{"type": "function", "function": {
    "name": "web_search",
    "description": "Search the web for current information",
    "parameters": {"type": "object", "properties": {
        "query": {"type": "string"}
    }, "required": ["query"]}
}}]
```

Privacy: https://search.scaff.dev/privacy
