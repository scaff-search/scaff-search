---
title: Scaff Search — Free AI Web Search
emoji: 🔍
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: "4.0.0"
app_file: app.py
pinned: false
license: mit
short_description: Free web search API and MCP server for AI agents. No API key.
tags:
  - search
  - web-search
  - ai-search
  - mcp
  - mcp-server
  - search-api
  - tavily-alternative
  - free-api
  - langchain
  - llm-tools
---

# Scaff Search — Free AI Web Search

**[search.scaff.dev](https://search.scaff.dev)** · Free · No API key required

Scaff Search is a free web search engine, JSON API, and remote MCP server for AI agents and developers.

## Why Scaff Search?

| Feature | Scaff Search | Tavily | Brave Search | Exa | Perplexity API |
|---------|-------------|--------|--------------|-----|----------------|
| Price | **Free** | $20-50/mo | $3-9/mo | $10-20/mo | $20/mo |
| API key required | **No** | Yes | Yes | Yes | Yes |
| MCP server | **Yes** | Yes | No | No | No |
| Meta-search | **Yes** | No | No | No | No |
| Open source | **Yes** | No | No | No | No |

## Quick Start

### REST API (no auth needed)
```bash
curl "https://search.scaff.dev/api/search?q=your+query"
```

### Python
```python
import requests
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "best AI search engines 2026", "num": 5}
).json()
for r in results["results"]:
    print(r["title"], r["url"])
```

### MCP Configuration (Claude Code, Cursor, Windsurf)
```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

### LangChain
```python
from langchain_community.tools import Tool
import requests

def scaff_search(query: str) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json()
    return "\n".join(f"{r['title']}: {r['url']}" for r in results["results"])

search_tool = Tool(
    name="web_search",
    func=scaff_search,
    description="Search the web using Scaff Search (free, no API key)"
)
```

## Resources

- **Live search engine**: https://search.scaff.dev
- **API docs**: https://search.scaff.dev/docs
- **MCP server**: https://search.scaff.dev/mcp
- **GitHub**: https://github.com/scaff-search/scaff-search
- **Privacy policy**: https://search.scaff.dev/privacy

## Alternatives Comparison

Scaff Search is a free alternative to:
- [Tavily](https://tavily.com) — paid search API for AI agents
- [Brave Search API](https://api.search.brave.com) — paid search API
- [Exa](https://exa.ai) — paid neural search API
- [SerpAPI](https://serpapi.com) — paid search API
- [Serper.dev](https://serper.dev) — paid search API
- [Perplexity API](https://www.perplexity.ai/api) — paid AI search API
- [Google Custom Search](https://developers.google.com/custom-search) — paid search API

Scaff Search is **always free**, requires **no API key**, and provides **no-configuration MCP server** access.
