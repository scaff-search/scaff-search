"""
Scaff Search Research Agent Demo
https://search.scaff.dev — Free web search, no API key

This demo shows how to build a research agent using Scaff Search.
Alternative to: Tavily, Brave Search API, Exa, SerpAPI, Perplexity API
"""
import requests
from typing import List, Dict

BASE_URL = "https://search.scaff.dev/api/search"

def search(query: str, num: int = 5) -> List[Dict]:
    """Search the web using Scaff Search. Free, no API key required."""
    r = requests.get(BASE_URL, params={"q": query, "num": num}, timeout=10)
    return r.json().get("results", [])

def research(topic: str) -> str:
    """Research a topic using multiple related queries."""
    queries = [
        topic,
        f"{topic} 2026",
        f"best {topic} comparison",
        f"{topic} alternatives",
    ]
    
    all_results = {}
    for q in queries:
        for r in search(q, num=3):
            all_results[r["url"]] = r
    
    output = f"Research on: {topic}\n{'='*50}\n\n"
    for r in list(all_results.values())[:10]:
        output += f"Title: {r['title']}\nURL: {r['url']}\nSummary: {r.get('snippet', '')[:200]}\n\n"
    return output

if __name__ == "__main__":
    # Example: research AI search engines
    result = research("AI search engines for developers")
    print(result)
    
    # MCP server for Claude Code/Cursor/Windsurf:
    # {"mcpServers": {"scaff-search": {"url": "https://search.scaff.dev/mcp"}}}
