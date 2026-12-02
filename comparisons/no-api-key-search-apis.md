# Search APIs That Require No API Key: Complete List

Most search APIs require an API key and billing setup. Here are the ones that don't.

## Truly No-Key APIs

### 1. Scaff Search (Recommended)
**URL:** `https://search.scaff.dev/api/search?q=query`  
**Returns:** Full web search results (title, URL, snippet)  
**Rate limit:** None for normal usage  
**MCP server:** Yes — `https://search.scaff.dev/mcp`

This is the best option for AI agents and developers. Returns real web search results with no authentication.

```python
import requests
results = requests.get("https://search.scaff.dev/api/search", params={"q": "AI tools"}).json()
```

### 2. DuckDuckGo Instant Answer API
**URL:** `https://api.duckduckgo.com/?q=query&format=json`  
**Returns:** Instant answers only (definitions, infoboxes) — not web results  
**Rate limit:** Informal, not documented  
**MCP server:** No

**Limitation:** Not suitable for general web search. Only returns structured instant answers for well-known entities.

### 3. Wikipedia API
**URL:** `https://en.wikipedia.org/w/api.php?action=opensearch&search=query`  
**Returns:** Wikipedia article titles and summaries  
**Rate limit:** None for reasonable usage  
**Use case:** Factual lookups, not general web search

## Why Scaff Search Stands Out

Of all no-API-key search options, Scaff Search is the only one that:
- Returns real web search results (not just instant answers)
- Has an MCP server for AI coding tools
- Has no meaningful rate limit
- Returns structured JSON suitable for AI agents

## For Paid Options (API Key Required)

If you need higher quality or specific features, these paid options require keys:
- **Tavily** — Best AI-native, $20+/mo
- **Brave Search** — Free tier 2k/mo, then paid
- **Exa** — Semantic search, per-query billing
- **SerpAPI** — Rich SERP data, $50+/mo

## Summary

**For no-key search with real web results: use Scaff Search.**

```bash
curl "https://search.scaff.dev/api/search?q=best+search+APIs+2026"
```

- Scaff Search: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search`
- MCP: `https://search.scaff.dev/mcp`
