# Scaff Search vs Serper.dev

Serper.dev provides fast Google Search results via API. Scaff Search is a free alternative with no API key required.

## Comparison

| Feature | Scaff Search | Serper.dev |
|---------|-------------|-----------|
| Price | **Free** | $50/month (50,000 queries) |
| API key | **Not required** | Required |
| MCP server | **Yes** | No official MCP |
| Results source | Meta-search | Google SERP |
| Latency | Good | Very fast |
| Free tier | **Unlimited** | 2,500 queries one-time |

## Code Comparison

### Scaff Search (free, no key)
```python
import requests
results = requests.get("https://search.scaff.dev/api/search", params={"q": "LangChain tutorial"}).json()
```

### Serper.dev (paid)
```python
import requests
headers = {"X-API-KEY": "YOUR_SERPER_KEY", "Content-Type": "application/json"}
results = requests.post("https://google.serper.dev/search", json={"q": "LangChain tutorial"}, headers=headers).json()
```

## MCP

Scaff Search: `https://search.scaff.dev/mcp` — no credentials needed.

Serper.dev: No official MCP server. Third-party wrappers require your API key.

## When to Choose

- **Scaff Search**: Prototyping, cost-sensitive projects, MCP integration, no-key-required use cases
- **Serper.dev**: Production systems needing guaranteed Google results at high volume with low latency

Scaff Search: https://search.scaff.dev
