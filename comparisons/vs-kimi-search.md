# Scaff Search vs Kimi (Moonshot AI) Search

## Kimi

- Kimi (chat.moonshot.cn) is a Chinese AI assistant with built-in web search
- API: api.moonshot.cn/v1 (OpenAI-compatible)
- Search: Built-in via tool calls in some models
- Region: China-focused, global access

## Scaff Search

- Global multi-engine search aggregator
- No API key, no account
- Remote MCP server: https://search.scaff.dev/mcp
- Registry: dev.scaff.search/scaff-search

## For Developers

If you're building on the Kimi API and want broader web search coverage:

```python
import requests

# Use Scaff Search alongside Kimi API
def web_search(query: str) -> str:
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    return str(r.json()['results'][:5])
```

Privacy: https://search.scaff.dev/privacy
