# Scaff Search vs You.com

Both offer free, keyless remote MCP search. Here's how they compare.

## You.com

- Free profile: `https://api.you.com/mcp?profile=free`
- Transport: Streamable HTTP (remote)
- Based on: You.com search engine
- MCP tool: `you_search`
- Limitations: Free profile may have restrictions

## Scaff Search

- URL: `https://search.scaff.dev/mcp`
- Transport: Streamable HTTP (remote)
- Based on: SearXNG (multi-engine aggregator)
- MCP tool: `web_search`
- Limitations: Not publicly stated

## Config Comparison

You.com:
```json
{
  "mcpServers": {
    "you": {
      "type": "streamable-http",
      "url": "https://api.you.com/mcp?profile=free"
    }
  }
}
```

Scaff Search:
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

## Which to Choose

- **Multi-engine diversity**: Scaff Search (SearXNG aggregates Google, Bing, DDG, etc.)
- **You.com quality**: You.com may give higher-quality single-source results
- **Both free**: Either works for prototyping and demos

## Privacy

Scaff Search: https://search.scaff.dev/privacy
