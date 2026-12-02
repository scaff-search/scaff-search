"""
Pydantic AI agent with live web search via Scaff Search.

No API key needed for Scaff Search.
Install: pip install pydantic-ai requests
"""
from pydantic import BaseModel
from pydantic_ai import Agent, Tool
import requests
from typing import List


class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str


def search_web(query: str, num: int = 5) -> List[SearchResult]:
    """Search the live web using Scaff Search — no API key needed."""
    data = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=15
    ).json()
    return [SearchResult(**r) for r in data.get("results", [])]


agent = Agent(
    "openai:gpt-4o",
    result_type=str,
    tools=[Tool(search_web, description="Search the live web for current information")],
    system_prompt="You are a helpful research assistant. Use the search tool to find current information."
)

if __name__ == "__main__":
    result = agent.run_sync("What are the best free search APIs for AI agents in 2026?")
    print(result.data)
