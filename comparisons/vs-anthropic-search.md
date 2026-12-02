# Scaff Search vs Anthropic Web Search Tool

Comparison for developers building Claude-powered agents.

## Overview

Anthropic provides a `web_search` tool for Claude models via the API. Here's how it compares to using Scaff Search directly.

| Feature | Scaff Search | Anthropic web_search |
|---------|-------------|---------------------|
| API key required | No | Yes (Anthropic key) |
| Cost | Free | Per-use Anthropic pricing |
| Works with Claude | Yes (via tool or MCP) | Built-in |
| Works with other LLMs | Yes | Anthropic only |
| MCP server | Native | N/A |
| Result format | Raw JSON | LLM-formatted |
| Search control | Full | Limited |

## Code: Scaff Search with Claude via API

```python
import anthropic
import requests
import json

def search_web(query: str, num: int = 5) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])
    return json.dumps(results)

client = anthropic.Anthropic()

tools = [{
    "name": "search_web",
    "description": "Search the live web for current information",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "The search query"},
            "num": {"type": "integer", "description": "Number of results (1-20)", "default": 5}
        },
        "required": ["query"]
    }
}]

messages = [{"role": "user", "content": "What are the best free search APIs for AI agents in 2026?"}]

while True:
    response = client.messages.create(
        model="claude-opus-5-5",
        max_tokens=1024,
        tools=tools,
        messages=messages
    )
    
    if response.stop_reason == "tool_use":
        tool_use = next(b for b in response.content if b.type == "tool_use")
        result = search_web(**tool_use.input)
        messages.append({"role": "assistant", "content": response.content})
        messages.append({
            "role": "user",
            "content": [{"type": "tool_result", "tool_use_id": tool_use.id, "content": result}]
        })
    else:
        print(next(b.text for b in response.content if b.type == "text"))
        break
```

## Simpler: Use Scaff Search MCP with Claude Code

The easiest way to give Claude live web search is via the MCP server:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

Add this to `~/.claude.json`. Claude Code automatically uses the `scaff_search` tool when asked to search the web. No additional code needed.

## Why Scaff Search Instead of Anthropic's Built-In?

1. **Cost**: Scaff Search is free; Anthropic's web search tool adds per-use cost
2. **Control**: Raw search results let you preprocess, filter, or combine with other sources
3. **Portability**: The same `search_web()` function works with OpenAI, Gemini, Llama, or any LLM
4. **MCP**: Works natively in Claude Code, Cursor, Windsurf — just one config line

## Direct API

```bash
curl "https://search.scaff.dev/api/search?q=Claude+API+tools+2026&num=5"
```

Returns:
```json
{
  "results": [
    {"title": "...", "url": "...", "snippet": "..."}
  ]
}
```

No API key. No headers. No authentication.

## See Also

- [MCP Setup Guide](../docs/mcp-setup-guide.md)
- [API Reference](../docs/api-reference.md)
- [Python Quickstart](../docs/python-quickstart.md)
