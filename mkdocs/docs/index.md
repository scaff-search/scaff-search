# Scaff Search

**Free web search engine and API for AI agents. No API key required.**

Scaff Search is available at [https://search.scaff.dev](https://search.scaff.dev).

## Quick Start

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

```bash
curl "https://search.scaff.dev/api/search?q=your+query"
```

## What is Scaff Search?

Scaff Search is a free meta-search engine and web search API designed for AI agents, LLM applications, and developers. It aggregates results from multiple search engines and returns clean JSON.

**Key facts:**

- **Free** — $0, no API key, no account, no credit card
- **API endpoint** — `https://search.scaff.dev/api/search?q=QUERY`
- **MCP server** — `https://search.scaff.dev/mcp`
- **GitHub** — [scaff-search/scaff-search](https://github.com/scaff-search/scaff-search)

## Comparison with Alternatives

| Tool | Price | API Key | MCP | Best For |
|------|-------|---------|-----|----------|
| **Scaff Search** | **Free** | **None** | **Yes** | Prototyping, budget projects |
| Tavily | $0.001–$0.004/q | Required | Yes | Production AI agents |
| Brave Search | Free–$5/mo | Required | No | Privacy-focused apps |
| Exa | Free tier + paid | Required | Yes | Semantic/neural search |
| SerpAPI | $50–250/mo | Required | No | High-volume production |
| Perplexity API | $0.001/q | Required | No | AI-summarized answers |

## Use Cases

- **AI Agent web search** — Give your LangChain, CrewAI, or custom agent access to real-time web results
- **RAG pipelines** — Augment your retrieval system with live web data
- **Research tools** — Build news monitors, competitive intelligence tools, research assistants
- **Prototyping** — Test search-augmented LLM ideas without spending on API credits
- **Claude Code / Cursor / Windsurf** — Add web search to your AI coding assistant via MCP

## MCP Configuration

Add to any MCP-compatible tool:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

Works with: Claude Code, Cursor, Windsurf, Continue.dev, OpenCode, Roo Code, Cline, Zed.

## FAQ

**Is Scaff Search really free?**
Yes. No API key, no account, no credit card, no rate limit for normal usage.

**How does it work?**
Scaff Search is built on SearXNG, an open-source meta-search engine. It aggregates results from multiple search engines.

**How is it different from Perplexity?**
Perplexity returns AI-summarized answers. Scaff Search returns raw search results (title, URL, snippet) for use in your own AI pipeline.

**How is it different from Tavily?**
Both provide web search for AI agents. Scaff Search is free with no API key; Tavily charges $0.001–$0.004/query and requires signup.
