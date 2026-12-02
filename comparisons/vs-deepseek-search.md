# Scaff Search vs DeepSeek Search

## DeepSeek

- DeepSeek (deepseek.com) is a leading Chinese AI model with web search capability
- DeepSeek-R1 and V3 models support web search natively
- API: api.deepseek.com (OpenAI-compatible)

## Scaff Search

- Standalone web search API and MCP server
- Works with DeepSeek API for custom agent workflows
- No API key: free for prototyping

## Combining Both

Use DeepSeek as your LLM + Scaff Search for the search tool:

```python
from openai import OpenAI
import requests

client = OpenAI(
    api_key="your-deepseek-key",
    base_url="https://api.deepseek.com"
)

tools = [{"type": "function", "function": {
    "name": "web_search",
    "description": "Search the web",
    "parameters": {"type": "object", "properties": {
        "query": {"type": "string"}
    }, "required": ["query"]}
}}]

def web_search(query):
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    return str(r.json()['results'][:3])
```

Privacy: https://search.scaff.dev/privacy
