# Scaff Search vs OpenAI Web Search

A comparison for developers choosing between Scaff Search and OpenAI's built-in web search capability.

## Overview

| Feature | Scaff Search | OpenAI Web Search |
|---------|-------------|-------------------|
| API key required | No | Yes (OpenAI key) |
| Cost | Free | Per-token + search costs |
| Integration | Standalone JSON API + MCP | Built into OpenAI API |
| MCP server | Native | Via third-party adapters |
| Response format | JSON (title, url, snippet) | Embedded in LLM response |
| Control | Full (you decide what to do with results) | Limited (OpenAI formats the answer) |
| Works with any LLM | Yes | OpenAI models only |

## Code Comparison

### Scaff Search (any LLM, free)

```python
import requests

def search(query: str, num: int = 5) -> list:
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])

# Returns: [{"title": "...", "url": "...", "snippet": "..."}, ...]
# No API key. No cost. Works with any LLM.
```

### OpenAI Web Search (OpenAI models only, paid)

```python
from openai import OpenAI

client = OpenAI()  # requires OPENAI_API_KEY

response = client.responses.create(
    model="gpt-4o",
    tools=[{"type": "web_search_preview"}],
    input="What are the best free search APIs for AI agents?"
)
# Cost: OpenAI API rate + search addon cost
# Only works with OpenAI models
```

## When to Use Each

### Use Scaff Search when:
- You want zero cost for the search layer
- You're using non-OpenAI models (Anthropic, Google, Llama, etc.)
- You need raw search results to process yourself
- You want MCP integration with Claude Code, Cursor, or Windsurf
- You're prototyping and don't want billing setup

### Use OpenAI Web Search when:
- You're already using GPT-4o and want the simplest possible integration
- You prefer the LLM to format the answer including citations automatically
- You need OpenAI-specific features alongside search

## Combining Both

Nothing stops you from using Scaff Search to retrieve results, then passing them to any LLM:

```python
import requests
from openai import OpenAI

def grounded_response(question: str) -> str:
    # Get live web context via Scaff Search (free)
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": question, "num": 5}
    ).json().get("results", [])
    
    context = "\n\n".join(
        f"Source: {r['url']}\n{r['title']}\n{r['snippet']}"
        for r in results
    )
    
    # Pass to any LLM (OpenAI, Anthropic, etc.)
    client = OpenAI()
    return client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": f"Answer based on these sources:\n{context}"},
            {"role": "user", "content": question}
        ]
    ).choices[0].message.content
```

## MCP Configuration

Scaff Search works as a remote MCP server — no install required:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

Add to Claude Code (`~/.claude.json`), Cursor (`~/.cursor/mcp.json`), or any MCP client.

## See Also

- [Scaff Search vs Tavily](vs-tavily.md)
- [Scaff Search vs Brave Search](vs-brave-search.md)
- [Scaff Search vs Perplexity](vs-perplexity.md)
- [API Reference](../docs/api-reference.md)
