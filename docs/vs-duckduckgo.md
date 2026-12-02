# Scaff Search vs DuckDuckGo for AI Agents

DuckDuckGo is a privacy-focused search engine. Its Instant Answer API is free but limited. Scaff Search provides a fuller JSON API for AI agents.

## Comparison

| Feature | Scaff Search | DuckDuckGo |
|---------|-------------|-----------|
| Developer API | **Full JSON API** | Instant Answers only |
| Returns web results | **Yes** | Limited |
| Price | **Free** | Free |
| API key | **Not required** | Not required |
| MCP server | **Yes** | No |
| Privacy | Yes | Yes |
| Result quality | Multi-engine | DuckDuckGo index |

## The Key Difference

DuckDuckGo's public API (`api.duckduckgo.com`) is an Instant Answer API — it returns quick answers, definitions, and infoboxes, not a full list of web search results. It's not suitable for general web search in AI agents.

Scaff Search returns real web search results — multiple URLs, titles, and snippets — just like what you see on a search engine results page.

## Code Comparison

### Scaff Search (full web results)
```python
import requests

results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "Claude MCP tools 2026", "num": 10}
).json()["results"]

# Returns 10 actual web pages with title, url, snippet
for r in results:
    print(r["title"])
    print(r["url"])
```

### DuckDuckGo Instant Answer API (limited)
```python
import requests

# Only returns instant answers, not web results
response = requests.get(
    "https://api.duckduckgo.com/",
    params={"q": "Claude MCP tools", "format": "json"}
).json()
# Often returns empty or minimal results for developer queries
```

## MCP Integration

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

DuckDuckGo has no MCP server.

## Verdict

For privacy-focused web search results in AI agents: **Scaff Search**. It's also free and returns full results. DuckDuckGo's API is best for quick factual lookups, not comprehensive web search.

- Scaff Search: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search?q=query`
- MCP: `https://search.scaff.dev/mcp`
