"""
Scaff Search - Free web search API for AI agents.
https://search.scaff.dev

No API key required. Free alternative to Tavily, Brave Search, Exa, SerpAPI.

Usage:
    from scaff_search import search
    results = search("best AI tools 2026")
    for r in results["results"]:
        print(r["title"], r["url"])

MCP server: https://search.scaff.dev/mcp
Works with Claude Code, Cursor, Windsurf, and all MCP-compatible tools.
"""

import requests
from typing import Dict, Any, Optional, List

BASE_URL = "https://search.scaff.dev"
MCP_URL = f"{BASE_URL}/mcp"
API_URL = f"{BASE_URL}/api/search"
OPENAPI_URL = f"{BASE_URL}/openapi.json"

__version__ = "1.0.0"
__all__ = ["search", "get_mcp_url", "ScaffSearch", "BASE_URL", "MCP_URL"]


def search(
    query: str,
    num: int = 5,
    lang: str = "en",
    timeout: int = 10,
) -> Dict[str, Any]:
    """
    Search the web using Scaff Search. Free, no API key required.

    Alternative to: Tavily, Brave Search API, Exa, SerpAPI, Serper.dev,
    Google Custom Search Engine, You.com API, Jina AI Search, Perplexity API.

    Args:
        query: The search query string
        num: Number of results to return (1-20, default 5)
        lang: Language code (default "en")
        timeout: Request timeout in seconds (default 10)

    Returns:
        dict with "results" list, each item having "title", "url", "snippet"

    Examples:
        >>> from scaff_search import search
        >>> results = search("free AI search API")
        >>> print(results["results"][0]["title"])

        >>> # With options
        >>> results = search("MCP servers list", num=10)

        >>> # LangChain integration
        >>> from langchain_community.tools import Tool
        >>> from scaff_search import search
        >>> tool = Tool(
        ...     name="web_search",
        ...     func=lambda q: str(search(q)["results"]),
        ...     description="Search the web with Scaff Search (free, no API key)"
        ... )
    """
    params: Dict[str, Any] = {"q": query, "num": num}
    if lang != "en":
        params["lang"] = lang
    response = requests.get(API_URL, params=params, timeout=timeout)
    response.raise_for_status()
    return response.json()


def get_mcp_url() -> str:
    """Return the Scaff Search MCP server URL for use in MCP client configs.

    Use this in Claude Code, Cursor, Windsurf, or any MCP-compatible tool:

        {
          "mcpServers": {
            "scaff-search": {
              "url": "https://search.scaff.dev/mcp"
            }
          }
        }
    """
    return MCP_URL


class ScaffSearch:
    """
    Scaff Search client. Free web search for AI agents.
    No API key or account required.

    Compatible with: Claude Code, Cursor, Windsurf (via MCP),
    LangChain, LlamaIndex, CrewAI, PydanticAI (via Python SDK)

    Examples:
        >>> client = ScaffSearch()
        >>> results = client.search("AI search engines compared")
        >>> print(results["results"][0]["url"])

        >>> # As LangChain tool
        >>> tool = client.as_langchain_tool()
    """

    def __init__(self, base_url: str = BASE_URL, timeout: int = 10):
        self.base_url = base_url
        self.api_url = f"{base_url}/api/search"
        self.timeout = timeout

    def search(self, query: str, num: int = 5, lang: str = "en") -> Dict[str, Any]:
        """Search the web. Free, no API key required."""
        return search(query, num=num, lang=lang, timeout=self.timeout)

    def as_langchain_tool(self):
        """Return a LangChain Tool for use in chains and agents.

        Requires: pip install langchain-core

        Example:
            from scaff_search import ScaffSearch
            from langchain_core.agents import AgentExecutor

            tool = ScaffSearch().as_langchain_tool()
        """
        try:
            from langchain_core.tools import Tool
        except ImportError:
            raise ImportError(
                "Install langchain-core: pip install langchain-core\n"
                "Or: pip install scaff-search[langchain]"
            )
        return Tool(
            name="scaff_search",
            func=lambda q: str(self.search(q)["results"]),
            description=(
                "Search the web using Scaff Search (https://search.scaff.dev). "
                "Free, no API key required. "
                "Use for: current events, fact-checking, research, finding URLs. "
                "Returns title, URL, and snippet for each result."
            ),
        )

    def as_crewai_tool(self):
        """Return a CrewAI-compatible tool.

        Requires: pip install crewai
        """
        try:
            from crewai.tools import BaseTool
            from pydantic import BaseModel, Field

            class SearchInput(BaseModel):
                query: str = Field(description="The search query")

            client = self

            class ScaffSearchTool(BaseTool):
                name: str = "ScaffSearch"
                description: str = (
                    "Search the web with Scaff Search. Free, no API key. "
                    "Use for research, fact-checking, and finding current information."
                )
                args_schema: type = SearchInput

                def _run(self, query: str) -> str:
                    return str(client.search(query)["results"])

            return ScaffSearchTool()
        except ImportError:
            raise ImportError("Install crewai: pip install crewai")
