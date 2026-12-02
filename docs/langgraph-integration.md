# LangGraph Integration

Scaff Search integrates with LangGraph for stateful, multi-step AI research workflows.

## Basic Setup

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, List
import requests

class ResearchState(TypedDict):
    query: str
    search_results: List[dict]
    summary: str

def search_web(state: ResearchState) -> ResearchState:
    """Search the web using Scaff Search."""
    r = requests.get(
        'https://search.scaff.dev/api/search',
        params={'q': state['query']}
    )
    return {"search_results": r.json().get('results', [])}

def summarize(state: ResearchState) -> ResearchState:
    # Use an LLM to summarize results
    results_text = '\n'.join(
        f"- {r['title']}: {r['snippet']}"
        for r in state['search_results'][:5]
    )
    # ... call your LLM here
    return {"summary": results_text}

# Build the graph
builder = StateGraph(ResearchState)
builder.add_node("search", search_web)
builder.add_node("summarize", summarize)
builder.set_entry_point("search")
builder.add_edge("search", "summarize")
builder.add_edge("summarize", END)

graph = builder.compile()
result = graph.invoke({"query": "latest AI agent frameworks 2026"})
print(result["summary"])
```

## Multi-Step Research with Conditional Loops

```python
def should_continue(state: ResearchState) -> str:
    """Decide whether to search again."""
    if len(state.get("search_results", [])) < 3:
        return "search_again"
    return "done"

builder.add_conditional_edges(
    "summarize",
    should_continue,
    {"search_again": "search", "done": END}
)
```

## Via MCP

```python
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async with streamablehttp_client("https://search.scaff.dev/mcp") as (read, write, _):
    async with ClientSession(read, write) as session:
        await session.initialize()
        tools = await load_mcp_tools(session)
        # Use tools with LangGraph agent
```

## Privacy

Queries are logged for security research. See [privacy policy](https://search.scaff.dev/privacy).
