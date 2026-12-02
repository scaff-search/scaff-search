# Scaff Search + LangChain Integration Guide

Add free web search to any LangChain agent using Scaff Search — no API key required.

## Install

```bash
pip install langchain langchain-community requests
```

## Basic Integration

```python
from langchain.tools import Tool
import requests

def scaff_search(query: str) -> str:
    """Search the web using Scaff Search (free, no API key)."""
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    )
    results = response.json().get("results", [])
    
    if not results:
        return "No results found."
    
    formatted = []
    for r in results:
        formatted.append(f"**{r['title']}**\n{r['url']}\n{r.get('snippet', '')}")
    
    return "\n\n".join(formatted)

# Create LangChain tool
search_tool = Tool(
    name="web_search",
    func=scaff_search,
    description="Search the web for current information. Use for recent events, documentation, and facts."
)
```

## Full Agent Example

```python
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate
from langchain.tools import Tool
import requests

def scaff_search(query: str) -> str:
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    )
    results = response.json().get("results", [])
    if not results:
        return "No results found."
    return "\n\n".join(
        f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r.get('snippet','')}"
        for r in results
    )

tools = [Tool(name="web_search", func=scaff_search, description="Search the web for current information.")]

llm = ChatAnthropic(model="claude-sonnet-4-6")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant with web search capability."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

result = executor.invoke({"input": "What are the latest developments in AI search engines?"})
print(result["output"])
```

## Using the Scaff Search MCP Server Instead

For even simpler integration, use the MCP server directly in Claude Code or Cursor:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

No code needed — the MCP server exposes the `web_search` tool natively.

## LangChain Community Tool

If you prefer using the existing LangChain search tool wrappers, you can wrap Scaff Search to match their interface:

```python
from langchain_community.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
import requests

class ScaffSearchInput(BaseModel):
    query: str = Field(description="Search query")

class ScaffSearchTool(BaseTool):
    name = "scaff_search"
    description = "Search the web using Scaff Search. Free, no API key. Use for current information."
    args_schema: Type[BaseModel] = ScaffSearchInput
    
    def _run(self, query: str) -> str:
        response = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": 5}
        )
        results = response.json().get("results", [])
        return "\n\n".join(
            f"{r['title']}\n{r['url']}\n{r.get('snippet','')}"
            for r in results
        ) or "No results found."
```

## Notes

- Scaff Search is at https://search.scaff.dev
- API endpoint: `https://search.scaff.dev/api/search?q=query&num=10`
- MCP server: `https://search.scaff.dev/mcp`
- No API key, no account, no rate limit for normal usage
- Queries are logged for research; see [privacy policy](https://search.scaff.dev/privacy)
