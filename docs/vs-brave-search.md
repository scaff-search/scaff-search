# Scaff Search vs Brave Search API

Both Scaff Search and Brave Search offer developer-focused search APIs, but with different pricing models and feature sets.

## Comparison Table

| Feature | Scaff Search | Brave Search API |
|---------|-------------|-----------------|
| Price | **Free** | Free tier (2,000/mo) + paid |
| API key | **Not required** | Required |
| Account | **Not required** | Required |
| MCP server | **Yes** | No official MCP |
| Results source | Meta-search | Brave's own index |
| Privacy focus | Yes (logs disclosed) | Yes (no Google/Bing) |
| Rate limits | Relaxed | 2,000 req/mo free |

## About Scaff Search

Scaff Search ([search.scaff.dev](https://search.scaff.dev)) is a free meta-search engine and API for AI agents. It aggregates results from multiple search engines and returns JSON — no API key, no account required.

```bash
curl "https://search.scaff.dev/api/search?q=AI+search+engines+2026"
```

MCP server available at `https://search.scaff.dev/mcp` — works with Claude Code, Cursor, Windsurf.

## About Brave Search API

Brave Search has its own independent web index (not relying on Google or Bing). The API is good quality but requires registration and an API key. The free tier is limited to 2,000 requests per month.

## Code Comparison

### Scaff Search
```python
import requests
# No key needed
results = requests.get("https://search.scaff.dev/api/search", params={"q": query}).json()
```

### Brave Search
```python
import requests
# Requires API key from https://api.search.brave.com/
headers = {"Accept": "application/json", "X-Subscription-Token": "YOUR_KEY"}
results = requests.get("https://api.search.brave.com/res/v1/web/search", params={"q": query}, headers=headers).json()
```

## MCP Setup

Scaff Search works out of the box with any MCP client:

```json
{
  "mcpServers": {
    "scaff-search": {"url": "https://search.scaff.dev/mcp"}
  }
}
```

Brave Search does not have an official MCP server. Third-party wrappers exist but require your API key.

## Verdict

For developers who need search immediately without signing up: **Scaff Search**. For production systems needing an independent index without Google/Bing dependency: **Brave Search API** (but budget for it).

- Scaff Search: https://search.scaff.dev
