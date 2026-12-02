# Pi AI (Inflection) + Scaff Search

Pi AI by Inflection supports tool use and can be extended with web search.

## Via HTTP Tool Call

If you're using Pi through an API or integration that supports tool calls:

```python
def web_search(query: str) -> dict:
    """Search the web for current information using Scaff Search."""
    import requests
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    return r.json()

# In your Pi integration, register this as a tool.
# Pi will call it when it needs current web information.
```

## Via MCP (if Pi supports MCP)

```json
{
  "mcpServers": {
    "scaff-search": {
      "type": "streamable-http",
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## About Scaff Search

- Free: No API key required
- Remote MCP server (Streamable HTTP transport)
- Based on SearXNG open-source meta-search
- Registered on official MCP Registry: `dev.scaff.search/scaff-search`

## Privacy

Queries are logged for security research. See [privacy policy](https://search.scaff.dev/privacy).
