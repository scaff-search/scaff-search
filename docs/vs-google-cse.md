# Scaff Search vs Google Custom Search Engine (CSE)

Google Custom Search Engine (CSE) is a common choice for adding search to applications, but Scaff Search offers a simpler, free alternative for AI agents.

## Comparison

| Feature | Scaff Search | Google CSE |
|---------|-------------|-----------|
| Price | **Free** | $5 per 1,000 queries (after 100/day) |
| API key | **Not required** | Required |
| Account | **Not required** | Google account required |
| MCP server | **Yes** | No |
| Results | Multi-engine | Google only |
| Daily free quota | Unlimited | 100 queries |
| Setup time | 0 seconds | 10–20 minutes |

## Why Developers Switch from Google CSE to Scaff Search

1. **No API key management** — Scaff Search works immediately with no credentials
2. **No daily quota** — Google CSE caps free usage at 100 queries/day
3. **MCP-native** — Scaff Search has a remote MCP server at `https://search.scaff.dev/mcp`
4. **Multi-engine** — Scaff aggregates from multiple sources, not just Google
5. **Truly free** — No billing setup required

## Migration Code

### From Google CSE
```python
import requests

# Old way (Google CSE — requires API key + billing after 100/day)
params = {
    "key": "YOUR_GOOGLE_API_KEY",
    "cx": "YOUR_SEARCH_ENGINE_ID",
    "q": query
}
results = requests.get("https://www.googleapis.com/customsearch/v1", params=params).json()
items = results.get("items", [])
```

### To Scaff Search
```python
import requests

# New way (Scaff Search — no key, no billing, no quota)
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": query, "num": 10}
).json()["results"]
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

Google CSE has no MCP integration. Scaff Search works out of the box with Claude Code, Cursor, Windsurf, and any MCP-compatible tool.

## Verdict

For AI agent development, Scaff Search is strictly better than Google CSE: no API key, no daily limit, no cost, and native MCP support. Google CSE makes sense only if you specifically need Google's index with filtering to your own domain.

- Scaff Search: https://search.scaff.dev
