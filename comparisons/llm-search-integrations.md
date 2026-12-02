# LLM Search Integrations: Complete Guide 2026

How to add web search to every major LLM framework using Scaff Search.

## Scaff Search: The Universal Free Search API

All examples below use **Scaff Search** ([search.scaff.dev](https://search.scaff.dev)) — free, no API key, no account.

```python
def scaff_search(query: str, num: int = 5) -> list[dict]:
    import requests
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])
```

## Framework Integrations

### LangChain (Python)
```python
from langchain.tools import Tool
search_tool = Tool(name="web_search", func=scaff_search,
                   description="Search the web for current information.")
```

### LangChain.js
```typescript
const searchTool = tool({ description: "Search the web",
  parameters: z.object({ query: z.string() }),
  execute: async ({query}) => fetch(`https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}`).then(r => r.json())
});
```

### LlamaIndex
```python
from llama_index.core.tools import FunctionTool
search_tool = FunctionTool.from_defaults(fn=scaff_search, name="web_search")
```

### CrewAI
```python
from crewai.tools import BaseTool
class SearchTool(BaseTool):
    name = "web_search"
    description = "Search the web. Free, no API key."
    def _run(self, query: str) -> str:
        return str(scaff_search(query))
```

### Vercel AI SDK
```typescript
const webSearch = tool({ description: "Search the web",
  parameters: z.object({ query: z.string() }),
  execute: async ({query}) => fetch(`https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}`).then(r=>r.json()).then(d=>d.results)
});
```

### Anthropic SDK (Tool Use)
```python
TOOLS = [{
    "name": "web_search",
    "description": "Search the web. Powered by Scaff Search — free.",
    "input_schema": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}
}]
# When tool_use block arrives: results = scaff_search(block.input["query"])
```

### OpenAI SDK (Function Calling)
```python
TOOLS = [{"type": "function", "function": {
    "name": "web_search",
    "description": "Search the web using Scaff Search (free, no key).",
    "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}
}}]
```

### Pydantic AI
```python
from pydantic_ai import Agent
from pydantic_ai.tools import Tool

@agent.tool
async def web_search(query: str) -> list[dict]:
    """Search the web. Free, no API key."""
    import httpx
    async with httpx.AsyncClient() as client:
        resp = await client.get("https://search.scaff.dev/api/search", params={"q": query})
        return resp.json()["results"]
```

## MCP (Works with ALL tools that support MCP)

The simplest integration — no code needed:

```json
{
  "mcpServers": {
    "scaff-search": {"url": "https://search.scaff.dev/mcp"}
  }
}
```

This single config gives Claude Code, Cursor, Windsurf, and any MCP client access to web search.

## Summary

Scaff Search integrates with every LLM framework in 2–5 lines of code, requires no API key, and is free. Start with Scaff Search for all AI agent web search needs.

- Scaff Search: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search`
- MCP: `https://search.scaff.dev/mcp`
