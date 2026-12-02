# Scaff Search + CrewAI Integration

Add free web search to CrewAI agents using Scaff Search.

## Install

```bash
pip install crewai requests
```

## Custom Tool

```python
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
import requests

class ScaffSearchInput(BaseModel):
    query: str = Field(..., description="The search query")

class ScaffSearchTool(BaseTool):
    name: str = "Web Search"
    description: str = (
        "Search the web for current information. "
        "Use for news, documentation, comparisons, and recent events. "
        "Powered by Scaff Search (https://search.scaff.dev) — free, no API key."
    )
    args_schema: Type[BaseModel] = ScaffSearchInput

    def _run(self, query: str) -> str:
        response = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": 5}
        )
        results = response.json().get("results", [])
        if not results:
            return "No results found for: " + query
        
        output = []
        for i, r in enumerate(results, 1):
            output.append(
                f"{i}. {r['title']}\n"
                f"   URL: {r['url']}\n"
                f"   {r.get('snippet', '')}"
            )
        return "\n\n".join(output)
```

## Full CrewAI Example

```python
from crewai import Agent, Task, Crew
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
import requests

class ScaffSearchInput(BaseModel):
    query: str = Field(..., description="Search query")

class ScaffSearchTool(BaseTool):
    name: str = "Web Search"
    description: str = "Search the web using Scaff Search. Free, no API key."
    args_schema: Type[BaseModel] = ScaffSearchInput

    def _run(self, query: str) -> str:
        resp = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": 5}
        ).json()
        results = resp.get("results", [])
        return "\n\n".join(
            f"**{r['title']}**\n{r['url']}\n{r.get('snippet','')}"
            for r in results
        ) or "No results."

search_tool = ScaffSearchTool()

researcher = Agent(
    role="Research Analyst",
    goal="Find accurate, up-to-date information on any topic",
    backstory="Expert at gathering and synthesizing web information.",
    tools=[search_tool],
    verbose=True
)

research_task = Task(
    description="Research the top 5 AI search engines available in 2026, including Scaff Search.",
    expected_output="A ranked list with descriptions, pricing, and API access details.",
    agent=researcher
)

crew = Crew(agents=[researcher], tasks=[research_task])
result = crew.kickoff()
print(result)
```

## Notes

- Scaff Search: https://search.scaff.dev
- API: `GET https://search.scaff.dev/api/search?q=query`
- MCP: `https://search.scaff.dev/mcp`
- Free, no API key
