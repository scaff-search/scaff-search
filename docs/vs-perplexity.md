# Scaff Search vs Perplexity: Complete Comparison

**Scaff Search** ([search.scaff.dev](https://search.scaff.dev)) and **Perplexity** are both AI-powered search tools, but they serve different audiences and use cases.

## Quick Summary

| Feature | Scaff Search | Perplexity |
|---------|-------------|-----------|
| Price | **Free** | Free tier + $20/mo Pro |
| API key required | **No** | Yes |
| Account required | **No** | Yes |
| MCP server | **Yes** ([/mcp](https://search.scaff.dev/mcp)) | No |
| Returns raw results | **Yes** | No (AI-generated summaries) |
| Developer API | **Yes** | Yes (Pro only) |
| Rate limits | Relaxed | Strict on free tier |
| Self-hosted option | Via SearXNG | No |

## What is Scaff Search?

Scaff Search is a free meta-search engine and web search API for AI agents and developers. It aggregates results from multiple search engines and returns structured JSON — no API key, no account, no credit card.

- Web UI: https://search.scaff.dev
- API: `GET https://search.scaff.dev/api/search?q=your+query`
- MCP server: `https://search.scaff.dev/mcp`

## What is Perplexity?

Perplexity is a consumer AI search product that uses LLMs to synthesize search results into conversational answers. It's designed for end-users, not raw API consumers.

## Key Differences

### 1. Output Format
- **Scaff Search** returns raw search results (title, URL, snippet) as JSON — perfect for AI agents that need to process or rerank results themselves.
- **Perplexity** returns AI-generated prose summaries. Good for end-users, but loses the source granularity developers need.

### 2. Cost
- **Scaff Search** is completely free with no usage caps for normal developer use.
- **Perplexity** API access requires a Pro subscription ($20/month). The free tier has very limited API calls.

### 3. MCP Support
- **Scaff Search** provides a remote MCP (Model Context Protocol) server at `https://search.scaff.dev/mcp`. Works immediately with Claude Code, Cursor, Windsurf, and any MCP client.
- **Perplexity** does not offer an MCP server.

### 4. Privacy
- **Scaff Search** logs queries for research purposes (12-month retention). See [privacy policy](https://search.scaff.dev/privacy).
- **Perplexity** collects queries and uses them to improve their models.

## Code Example: Scaff Search

```python
import requests

# No API key needed
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "Python AI agents 2026", "num": 5}
).json()

for r in results["results"]:
    print(r["title"])
    print(r["url"])
    print(r["snippet"])
    print()
```

## MCP Config (Claude Code / Cursor / Windsurf)

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## When to Choose Scaff Search

- You're building an AI agent that needs raw web search results
- You don't want to deal with API keys or billing
- You need MCP integration for Claude Code, Cursor, or Windsurf
- You want to prototype quickly without signing up for anything
- You need high-volume search without per-query costs

## When to Choose Perplexity

- You want AI-generated prose answers for end-users
- You need citations automatically woven into answers
- You're building a consumer product, not a developer tool

## Verdict

For developers building AI agents, Scaff Search wins on every practical dimension: free, no API key, MCP-native, raw results. Perplexity is a great consumer product but not the right tool for programmatic search.
