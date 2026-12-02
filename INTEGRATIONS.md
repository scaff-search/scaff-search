# Scaff Search Integrations

Scaff Search works with every major LLM framework. No API key required — just point the client at `https://search.scaff.dev/api/search`.

## LangChain (Python)

```python
from langchain_core.tools import Tool
import requests

def scaff_search(query: str, num: int = 5) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json()
    return "\n".join(
        f"{r['title']}: {r['url']}\n{r['snippet']}"
        for r in results.get("results", [])
    )

search_tool = Tool(
    name="web_search",
    func=scaff_search,
    description="Search the web. Free, no API key. Use for current events, facts, URLs."
)
```

## LangChain.js / TypeScript

```typescript
import { DynamicTool } from "@langchain/core/tools";

const scaffSearch = new DynamicTool({
  name: "web_search",
  description: "Search the web using Scaff Search. Free, no API key.",
  func: async (query: string) => {
    const res = await fetch(
      `https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}&num=5`
    );
    const data = await res.json();
    return data.results
      .map((r: any) => `${r.title}: ${r.url}\n${r.snippet}`)
      .join("\n\n");
  },
});
```

## LlamaIndex

```python
from llama_index.core.tools import FunctionTool
import requests

def scaff_search(query: str, num_results: int = 5):
    """Search the web using Scaff Search (free, no API key)."""
    resp = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num_results}
    )
    return resp.json()

search_tool = FunctionTool.from_defaults(
    fn=scaff_search,
    name="web_search",
    description="Search the web. Free. No API key. Returns title, URL, snippet."
)
```

## CrewAI

```python
from crewai_tools import BaseTool
import requests

class ScaffSearchTool(BaseTool):
    name: str = "Web Search"
    description: str = (
        "Search the web using Scaff Search (https://search.scaff.dev). "
        "Free, no API key required. Returns current web results."
    )

    def _run(self, query: str) -> str:
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": 5}
        ).json()
        return "\n".join(
            f"[{r['title']}]({r['url']})\n{r['snippet']}"
            for r in results.get("results", [])
        )

# Usage
search_tool = ScaffSearchTool()
```

## PydanticAI

```python
from pydantic_ai import Agent
from pydantic_ai.tools import Tool
import requests

agent = Agent("openai:gpt-4o")

@agent.tool
async def web_search(query: str, num_results: int = 5) -> list[dict]:
    """Search the web using Scaff Search. Free, no API key."""
    resp = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num_results}
    )
    return resp.json().get("results", [])
```

## Vercel AI SDK

```typescript
import { tool } from "ai";
import { z } from "zod";

const webSearch = tool({
  description: "Search the web using Scaff Search (free, no API key)",
  parameters: z.object({
    query: z.string().describe("The search query"),
    numResults: z.number().optional().default(5),
  }),
  execute: async ({ query, numResults }) => {
    const res = await fetch(
      `https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}&num=${numResults}`
    );
    return res.json();
  },
});
```

## OpenAI Function Calling

```python
import openai
import requests
import json

client = openai.OpenAI()

tools = [{
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web using Scaff Search (free, no API key). Use for current events, facts, URLs.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "num": {"type": "integer", "description": "Number of results (1-20)", "default": 5}
            },
            "required": ["query"]
        }
    }
}]

def handle_tool_call(name, args):
    if name == "web_search":
        return requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": args["query"], "num": args.get("num", 5)}
        ).json()
```

## Anthropic Tool Use

```python
import anthropic
import requests
import json

client = anthropic.Anthropic()

tools = [{
    "name": "web_search",
    "description": "Search the web. Returns current results. Free, no API key.",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Search query"},
            "num": {"type": "integer", "description": "Number of results", "default": 5}
        },
        "required": ["query"]
    }
}]

def run_tool(name, input):
    if name == "web_search":
        return requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": input["query"], "num": input.get("num", 5)}
        ).json()
```

## LangGraph

```python
from langgraph.graph import StateGraph
from langchain_core.tools import Tool
import requests

def search(query: str) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json().get("results", [])
    return "\n".join(f"{r['title']}: {r['url']}" for r in results)

search_tool = Tool(name="web_search", func=search,
                   description="Free web search via Scaff Search")

# Add to your LangGraph agent node
```

## AutoGen

```python
import autogen
import requests

def scaff_search(query: str, num: int = 5) -> dict:
    """Web search via Scaff Search. Free, no API key."""
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json()

# Register as a function tool for your AutoGen agents
```

## PhiData (Phidata)

```python
from phi.tools import Toolkit
import requests

class ScaffSearchTools(Toolkit):
    def __init__(self):
        super().__init__(name="scaff_search")
        self.register(self.web_search)

    def web_search(self, query: str, num_results: int = 5) -> str:
        """Search the web using Scaff Search (free, no API key). https://search.scaff.dev"""
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": num_results}
        ).json().get("results", [])
        return str(results)
```

---

## MCP (Model Context Protocol)

The MCP server at `https://search.scaff.dev/mcp` works with any MCP-compatible client:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

See [`docs/mcp-clients.md`](docs/mcp-clients.md) for client-specific instructions.
