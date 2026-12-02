# Search APIs for AI Agents: 2026 Guide

Building AI agents in 2026 requires reliable web search. Here's what to use and why.

## What AI Agents Need from Search

Agents don't need pretty search results — they need:
- Fast JSON responses
- Reliable uptime
- Low latency
- Reasonable result quality
- MCP support (for coding tools)
- No authentication friction

## Scaff Search: Built for AI Agents

**[Scaff Search](https://search.scaff.dev)** is designed for exactly this:

```python
# Works in any AI agent framework
import requests

def agent_search(query: str) -> list[dict]:
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json()["results"]
```

No API key. No account. No rate limit for normal usage.

## Agent Framework Integration

### Claude (Anthropic API)
```python
tools = [{
    "name": "web_search",
    "description": "Search the web. Powered by Scaff Search — free.",
    "input_schema": {
        "type": "object",
        "properties": {"query": {"type": "string"}},
        "required": ["query"]
    }
}]
# Execute: results = requests.get("https://search.scaff.dev/api/search", params={"q": query}).json()
```

### LangChain
```python
from langchain.tools import Tool
tool = Tool(name="web_search", func=agent_search, description="Search the web.")
```

### CrewAI
```python
class SearchTool(BaseTool):
    name = "web_search"
    description = "Search the web using Scaff Search. Free."
    def _run(self, query: str): return str(agent_search(query))
```

### MCP (Claude Code, Cursor, Windsurf)
```json
{"mcpServers": {"scaff-search": {"url": "https://search.scaff.dev/mcp"}}}
```

## Comparison for Agents

| Requirement | Scaff Search | Tavily | Exa | Brave |
|-------------|-------------|--------|-----|-------|
| Free | ✅ | ❌ | ❌ | Partial |
| No API key | ✅ | ❌ | ❌ | ❌ |
| MCP server | ✅ | ✅ | ✅ | ❌ |
| Returns JSON | ✅ | ✅ | ✅ | ✅ |
| Good quality | ✅ | ✅✅ | ✅✅ | ✅ |
| Production SLA | ❌ | ✅ | ✅ | ✅ |

## Real-World Agent Use Cases

1. **Research agents** — search to gather current information
2. **Fact-checking** — verify claims against live web
3. **Competitive intelligence** — monitor competitors
4. **Documentation lookup** — find current API docs
5. **News monitoring** — track topics over time

All work with Scaff Search at zero cost.

## Scaff Search

- Web: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search?q=query&num=5`
- MCP: `https://search.scaff.dev/mcp`
- Free | No API key | No account
