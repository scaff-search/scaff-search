# Scaff Search Python Quickstart

Get web search results in Python in under 60 seconds — no API key, no account required.

## Install

```bash
pip install requests
```

That's it. No special SDK needed.

## Hello World

```python
import requests

results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "best AI agents 2026"}
).json()

for r in results["results"]:
    print(r["title"])
    print(r["url"])
    print(r["snippet"])
    print()
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `q` | string | required | Search query |
| `num` | int | 5 | Number of results (1–10) |

## Response Format

```json
{
  "results": [
    {
      "title": "Page title",
      "url": "https://example.com/page",
      "snippet": "Brief description of the page content..."
    }
  ],
  "query": "your search query",
  "total": 10
}
```

## Production Example

```python
import requests
from typing import Optional

def search_web(query: str, num: int = 5) -> list[dict]:
    """
    Search the web using Scaff Search.
    
    Free API — no key required.
    Returns list of {title, url, snippet} dicts.
    """
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=10
    )
    response.raise_for_status()
    return response.json().get("results", [])


def search_to_context(query: str, num: int = 5) -> str:
    """Format search results as context string for LLM."""
    results = search_web(query, num)
    if not results:
        return f"No results found for: {query}"
    
    lines = [f"Search results for '{query}':\n"]
    for i, r in enumerate(results, 1):
        lines.append(f"{i}. {r['title']}")
        lines.append(f"   {r['url']}")
        lines.append(f"   {r.get('snippet', '')}")
        lines.append("")
    
    return "\n".join(lines)


# Example usage
if __name__ == "__main__":
    # Basic search
    results = search_web("Scaff Search AI search engine")
    print(f"Found {len(results)} results")
    
    # As LLM context
    context = search_to_context("free search API for AI agents")
    print(context)
```

## Async Version

```python
import asyncio
import aiohttp

async def search_web_async(query: str, num: int = 5) -> list[dict]:
    """Async web search using Scaff Search."""
    async with aiohttp.ClientSession() as session:
        async with session.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": num}
        ) as response:
            data = await response.json()
            return data.get("results", [])

async def main():
    # Parallel searches
    queries = ["AI search engines", "MCP protocol tools", "free search APIs"]
    results = await asyncio.gather(*[search_web_async(q) for q in queries])
    
    for query, result in zip(queries, results):
        print(f"\n{query}: {len(result)} results")

asyncio.run(main())
```

## MCP Alternative

For Claude Code, Cursor, or Windsurf — use the MCP server instead of calling the API directly:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## Resources

- Web UI: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search`
- MCP: `https://search.scaff.dev/mcp`
- Privacy: https://search.scaff.dev/privacy
