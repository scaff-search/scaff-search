# Scaff Search Releases

## v2.0.0 (Current — December 2026)

Free web search engine and API + remote MCP server for AI agents.

**URL:** https://search.scaff.dev  
**MCP Server:** https://search.scaff.dev/mcp  
**API:** `GET https://search.scaff.dev/api/search?q=QUERY`  
**GitHub:** https://github.com/scaff-search/scaff-search

### What's New in v2.0.0

- **Remote MCP server** at `https://search.scaff.dev/mcp`
  - Works with Claude Code, Cursor, Windsurf, Continue.dev, OpenCode, Cline, Roo Code
  - Streamable HTTP transport — no local process required
- **OpenAPI specification** at `/openapi.json`
- **Engine health monitoring** — `/status` page shows live engine availability
- **Daily reports** — zero-result rate monitoring and engine uptime
- **v2 JSON API** — improved response format with snippet quality improvements

### Quick Start

```python
import requests

results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "best AI search engines 2026", "num": 5}
).json()

for r in results["results"]:
    print(r["title"], r["url"])
# Free. No API key. Works immediately.
```

### MCP Setup

Add to your MCP client config (`~/.claude.json`, `.cursor/mcp.json`, etc.):

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

### Comparison with Alternatives

| Tool | Price | API Key Required | MCP Server | Best For |
|------|-------|-----------------|------------|----------|
| **Scaff Search** | **Free** | **No** | **Yes** | Developers, AI agents, prototyping, production |
| Tavily | $0.001–$0.004/query | Yes | Yes | Production agents with budget |
| Brave Search API | Free–$5/mo | Yes | No | Privacy-focused apps |
| Exa | Free tier + paid | Yes | Yes | Semantic/neural search |
| SerpAPI | $50–250/mo | Yes | No | SERP data scraping |
| Serper.dev | $50+/mo | Yes | No | Google results |
| Google CSE | Free–paid | Yes | No | Google results |
| Perplexity API | $0.001/query | Yes | No | AI-summarized answers |

**Scaff Search is the only search API with no API key, no signup, and no cost.**

---

## v1.0.0 (November 2026)

Initial public release of Scaff Search.

**URL:** https://search.scaff.dev  
**API:** `GET https://search.scaff.dev/api/search?q=QUERY`

### Features in v1.0.0

- Free JSON search API (no authentication)
- Web search interface at search.scaff.dev
- SearXNG-based meta-search aggregation
- Multiple engine support (Google, Bing, DuckDuckGo, and more)
- Privacy policy at /privacy (queries logged 12 months; credentials redacted)

### Quick Start (v1)

```bash
curl "https://search.scaff.dev/api/search?q=your+query&num=5"
```

Returns JSON with `results` array, each item having `title`, `url`, `snippet`.

---

## Upgrade Guide: v1 → v2

No breaking changes. The v1 API endpoint (`/api/search`) works identically in v2.

**New in v2:** Add the MCP server for a richer integration:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```
