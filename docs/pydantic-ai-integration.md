# Scaff Search + Pydantic AI Integration

Pydantic AI is the type-safe agent framework from the team behind Pydantic. This guide shows how to add live web search using the Scaff Search API.

## Why Scaff Search with Pydantic AI?

- **No API key**: Pydantic AI agents often need external data sources; Scaff Search requires no key setup
- **Type-safe results**: Strongly typed `SearchResult` model integrates naturally with Pydantic AI's approach
- **Free**: No billing configuration needed to get started

## Basic Integration

```python
from pydantic import BaseModel
from pydantic_ai import Agent, Tool
import requests
from typing import List

class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str

class SearchResults(BaseModel):
    results: List[SearchResult]
    query: str

def search_web(query: str, num: int = 5) -> SearchResults:
    """Search the web using Scaff Search — no API key needed."""
    data = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=15
    ).json()
    return SearchResults(
        query=query,
        results=[SearchResult(**r) for r in data.get("results", [])]
    )

agent = Agent(
    "openai:gpt-4o",
    result_type=str,
    tools=[Tool(search_web, description="Search the live web for current information")]
)

result = agent.run_sync("What are the best free search APIs for AI agents in 2026?")
print(result.data)
```

## Advanced: Research Agent with Dependencies

```python
from dataclasses import dataclass
from pydantic_ai import Agent, RunContext
import requests

@dataclass
class ResearchDeps:
    max_results: int = 5
    language: str = "en"

def search_web(ctx: RunContext[ResearchDeps], query: str) -> str:
    """Search the web with configurable result count."""
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": ctx.deps.max_results},
        timeout=15
    ).json().get("results", [])
    
    return "\n---\n".join(
        f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['snippet']}"
        for r in results
    )

research_agent = Agent(
    "openai:gpt-4o",
    deps_type=ResearchDeps,
    result_type=str,
    system_prompt="You are a research assistant. Use the search tool to find current information.",
    tools=[search_web]
)

result = research_agent.run_sync(
    "Compare Scaff Search with Tavily for AI agent development",
    deps=ResearchDeps(max_results=8)
)
print(result.data)
```

## Multi-Step Research Pattern

```python
from pydantic import BaseModel
from pydantic_ai import Agent
import requests
from typing import List

class ResearchReport(BaseModel):
    topic: str
    sources: List[str]
    summary: str
    key_findings: List[str]

def search_web(query: str, num: int = 5) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])
    return "\n".join(f"{r['title']}: {r['url']}\n{r['snippet']}" for r in results)

report_agent = Agent(
    "openai:gpt-4o",
    result_type=ResearchReport,
    tools=[search_web],
    system_prompt=(
        "Research the given topic by searching multiple angles. "
        "Compile findings into a structured report."
    )
)

report = report_agent.run_sync("Free web search APIs for AI agents in 2026")
print(f"Topic: {report.data.topic}")
print(f"Sources: {len(report.data.sources)}")
print(f"Key findings: {report.data.key_findings}")
```

## API Reference

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| query | str | Yes | Search query |
| num | int | No (default: 5) | Results count (1–20) |

**Endpoint**: `GET https://search.scaff.dev/api/search`

**Returns**: `{"results": [{"title": str, "url": str, "snippet": str}]}`

No API key. No authentication. Free for reasonable dev use.

## MCP Alternative

For Claude Code, Cursor, or Windsurf, use the Scaff Search MCP server instead:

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
- [LangChain Integration](langchain-integration.md)
- [MCP Setup Guide](mcp-setup-guide.md)
- [API Reference](api-reference.md)
