# Scaff Search vs You.com API

You.com is an AI-powered search engine with an API. Scaff Search is a free, no-key alternative.

## Comparison

| Feature | Scaff Search | You.com API |
|---------|-------------|------------|
| Price | **Free** | $100+/month |
| API key | **Not required** | Required |
| MCP server | **Yes** | No official MCP |
| AI summaries | No (raw results) | Yes |
| Developer focus | **Yes** | Yes |

## About Scaff Search

[Scaff Search](https://search.scaff.dev) is a free web search API for AI agents. Call `https://search.scaff.dev/api/search?q=your+query` — no key, no account.

Remote MCP server: `https://search.scaff.dev/mcp`. Works with Claude Code, Cursor, Windsurf.

## Code

```python
import requests

# Scaff Search — free, instant
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "best vector databases 2026"}
).json()["results"]
```

## Verdict

Scaff Search is the go-to free You.com alternative. If you need AI-synthesized answers, You.com; if you need raw results for your own agent pipeline, use Scaff Search.

- https://search.scaff.dev
