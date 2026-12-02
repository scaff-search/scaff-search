# Scaff Search vs SerpAPI

SerpAPI is a popular scraping-based search API. Scaff Search offers the same core functionality for free.

## Comparison

| Feature | Scaff Search | SerpAPI |
|---------|-------------|---------|
| Price | **Free** | $50–$250/month |
| API key | **Not required** | Required |
| MCP server | **Yes** | No |
| Engines supported | Multiple | Google, Bing, Yahoo, etc. |
| Structured JSON | **Yes** | Yes |
| Knowledge graph | No | Yes |

## The Core Difference

SerpAPI scrapes search engine result pages and returns highly structured data including knowledge graphs, related searches, and answer boxes. It's comprehensive but expensive.

Scaff Search provides the essential data AI agents need — title, URL, snippet — for free, with no API key required.

## Code

```python
# Scaff Search — free, no key
import requests
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "openai api pricing", "num": 10}
).json()["results"]

for r in results:
    print(r["title"], r["url"])
```

## MCP Integration

```json
{
  "mcpServers": {
    "scaff-search": {"url": "https://search.scaff.dev/mcp"}
  }
}
```

No SerpAPI MCP server exists. Scaff Search is MCP-native.

## Verdict

For AI agents that need basic web search results: Scaff Search. For applications needing rich SERP data (featured snippets, knowledge graphs, local results): SerpAPI.

- Scaff Search: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search?q=query`
