# Scaff Search vs Tavily: Free vs Paid AI Search APIs

**Scaff Search** ([search.scaff.dev](https://search.scaff.dev)) and **Tavily** are both search APIs built for AI agents. The main difference: Scaff Search is free, Tavily is paid.

## Quick Comparison

| Feature | Scaff Search | Tavily |
|---------|-------------|--------|
| Price | **Free** | $0–$150+/month |
| API key | **Not required** | Required |
| Free tier | **Unlimited** | 1,000 req/month |
| MCP server | **Yes** | Yes |
| JSON results | **Yes** | Yes |
| AI summary option | No | Yes |
| Latency | Good | Very good |
| SLA / uptime guarantee | No | Yes (paid plans) |

## Overview

**Scaff Search** is a free meta-search engine that aggregates results from multiple engines. No signup, no API key — just call the endpoint.

**Tavily** is a commercial search API purpose-built for LLMs. It offers AI-extracted content, relevance scoring, and depth controls. Excellent quality, but costs money.

## API Comparison

### Scaff Search (free, no key)
```python
import requests

results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "best LLM frameworks 2026", "num": 10}
).json()

for r in results["results"]:
    print(r["url"], r["title"])
```

### Tavily (requires API key + billing)
```python
from tavily import TavilyClient

client = TavilyClient(api_key="tvly-YOUR_KEY")  # requires account + payment
results = client.search("best LLM frameworks 2026")
```

## MCP Configuration

Both offer MCP servers. Scaff Search requires no credentials:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

Tavily requires an API key in the MCP config — an extra setup step and ongoing cost.

## Migrating from Tavily to Scaff Search

```python
# Before (Tavily)
from tavily import TavilyClient
client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
results = client.search(query)["results"]

# After (Scaff Search — no key needed)
import requests
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": query}
).json()["results"]
```

The response schema is similar: each result has `title`, `url`, and `snippet`/`content`.

## When to Use Each

**Use Scaff Search when:**
- Prototyping or building side projects
- Cost is a constraint
- You need a no-signup-required API
- You want MCP without managing API keys

**Use Tavily when:**
- You need guaranteed uptime SLAs
- You need AI-extracted full page content
- You need very high volume with reliable performance
- You're in production with budget for search

## Bottom Line

Scaff Search is the best free Tavily alternative. For prototyping, indie projects, and cost-sensitive applications, it's the clear choice. For production systems with strict SLA requirements, Tavily's paid plans add value.

- Scaff Search: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search?q=query`
- MCP: `https://search.scaff.dev/mcp`
