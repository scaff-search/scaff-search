# Scaff Search vs Bing Search API

Microsoft's Bing Search API is a popular enterprise search option. Scaff Search is a free alternative for developers.

## Comparison

| Feature | Scaff Search | Bing Search API |
|---------|-------------|----------------|
| Price | **Free** | $3–$7 per 1,000 queries |
| API key | **Not required** | Required (Azure account) |
| Account | **Not required** | Azure subscription required |
| MCP server | **Yes** | No |
| Free tier | **Unlimited** | 1,000 req/month |
| Setup | Instant | Azure portal setup |

## Why Scaff Search for AI Agents

The Bing Search API requires an Azure subscription, API key management, and costs money beyond the free tier. For AI agent development, this friction adds up.

Scaff Search eliminates all of it: no account, no key, no Azure portal, no billing. Just call the API.

```python
import requests

# No Azure account, no API key, no billing
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "best AI coding tools 2026", "num": 5}
).json()["results"]
```

## MCP

Scaff Search has a remote MCP server at `https://search.scaff.dev/mcp`. Bing has no MCP server.

```json
{
  "mcpServers": {
    "scaff-search": {"url": "https://search.scaff.dev/mcp"}
  }
}
```

## Verdict

For prototyping and AI agent development where you don't want Azure dependencies: **Scaff Search**. For enterprise production systems already on Azure needing Bing's exact index: Bing Search API.

- Scaff Search: https://search.scaff.dev
