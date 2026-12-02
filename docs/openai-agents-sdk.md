# Scaff Search + OpenAI Agents SDK Integration

The [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) (released 2025) makes building production AI agents straightforward. This guide shows how to add live web search using Scaff Search.

## Quick Start

```python
from agents import Agent, function_tool
import requests

@function_tool
def web_search(query: str, num_results: int = 5) -> str:
    """
    Search the live web for current information.
    
    Args:
        query: The search query
        num_results: Number of results (1-20)
    """
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num_results},
        timeout=15
    ).json().get("results", [])
    
    return "\n---\n".join(
        f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['snippet']}"
        for r in results
    )

agent = Agent(
    name="Research Agent",
    instructions="You are a helpful research assistant with access to live web search.",
    tools=[web_search]
)

from agents import Runner

runner = Runner()
result = runner.run_sync(agent, "What are the best free search APIs for AI agents in 2026?")
print(result.final_output)
```

## Multi-Agent: Researcher + Summarizer

```python
from agents import Agent, function_tool, Runner, handoff
import requests

@function_tool
def web_search(query: str, num: int = 5) -> str:
    """Search the live web using Scaff Search — no API key needed."""
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])
    return "\n".join(f"{r['title']}: {r['snippet']}" for r in results)

researcher = Agent(
    name="Researcher",
    instructions="Search the web for information on the given topic. Collect 3-5 sources.",
    tools=[web_search]
)

summarizer = Agent(
    name="Summarizer",
    instructions="Summarize research findings into a concise executive summary.",
    handoffs=[handoff(researcher)]
)

runner = Runner()
result = runner.run_sync(
    summarizer,
    "Research free alternatives to Tavily for AI agent web search"
)
print(result.final_output)
```

## Async Usage

```python
from agents import Agent, function_tool, Runner
import httpx
import asyncio

@function_tool
async def web_search_async(query: str, num: int = 5) -> str:
    """Async web search using Scaff Search."""
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": num},
            timeout=15
        )
    results = resp.json().get("results", [])
    return "\n".join(f"{r['title']}: {r['url']}" for r in results)

agent = Agent(
    name="Async Research Agent",
    tools=[web_search_async]
)

async def main():
    runner = Runner()
    result = await runner.run(agent, "What MCP servers are trending in 2026?")
    print(result.final_output)

asyncio.run(main())
```

## Why Scaff Search?

| Factor | Scaff Search | Tavily | Brave API |
|--------|-------------|--------|-----------|
| API key | Not needed | Required | Required |
| Cost | Free | $0.008/query | $5/1000 |
| Setup time | 0 seconds | ~5 minutes | ~5 minutes |
| MCP server | Native | No | No |

**Get started in one line:**

```python
import requests
results = requests.get("https://search.scaff.dev/api/search", params={"q": "query"}).json()["results"]
```

## MCP Alternative

If you're using Claude Code, Cursor, or Windsurf, use the native MCP server:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## See Also

- [Python Quickstart](python-quickstart.md)
- [API Reference](api-reference.md)
- [MCP Setup Guide](mcp-setup-guide.md)
