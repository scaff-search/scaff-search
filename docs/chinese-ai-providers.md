# Scaff Search with Chinese AI Providers

Scaff Search works with Chinese AI providers that support MCP or HTTP tool calls.

## Kimi (Moonshot AI)

Kimi supports tool calls. Use Scaff Search as an HTTP tool:

```python
import requests

def web_search(query: str) -> dict:
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    return r.json()

# In Kimi tool definition:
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

## Qwen (Alibaba Tongyi)

Qwen-turbo and Qwen-max support function calling:

```python
from openai import OpenAI  # Qwen uses OpenAI-compatible API

client = OpenAI(
    api_key="your-dashscope-api-key",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

def web_search(query: str) -> str:
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    return str(r.json()['results'][:3])
```

## Doubao (ByteDance)

Doubao supports tool calls via the ByteDance API. Use the same HTTP approach.

## DeepSeek

DeepSeek uses an OpenAI-compatible API and supports function calling:

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-deepseek-api-key",
    base_url="https://api.deepseek.com"
)
# Standard function calling with web_search tool
```

## MCP with Chinese AI Clients

Some Chinese AI desktop applications support MCP:

- **Cherry Studio**: Supports MCP. Add `{"type":"streamable-http","url":"https://search.scaff.dev/mcp"}`
- **OpenChat**: Check settings for MCP server configuration

No API key needed for Scaff Search regardless of which provider you use.

## Privacy

Queries are logged for security research. See [privacy policy](https://search.scaff.dev/privacy).
