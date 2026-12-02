# MCP Search Servers Compared: 2026

Remote MCP search servers let AI coding tools like Claude Code, Cursor, and Windsurf search the web during tasks.

## Comparison Table

| MCP Server | Price | Auth Required | Transport | Maintained |
|-----------|-------|---------------|-----------|-----------|
| **Scaff Search** | **Free** | **None** | Streamable HTTP | Yes |
| Tavily MCP | Paid | API Key | stdio/HTTP | Yes |
| Exa MCP | Paid | API Key | stdio | Yes |
| Brave Search MCP | Free tier / Paid | API Key | stdio | Yes |
| DuckDuckGo MCP | Community | None | stdio | Variable |
| Perplexity MCP | Paid | API Key | stdio | Yes |

## Scaff Search MCP

The simplest MCP search server. No credentials, no billing.

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

Works in: Claude Code, Cursor, Windsurf, Claude Desktop, Continue.dev, Zed, OpenCode, Roo Code, Aider.

**Server:** `https://search.scaff.dev/mcp`  
**Protocol:** Streamable HTTP (MCP 2025-03)  
**Tool:** `web_search(query, num)`

## Setup by Client

### Claude Code
```bash
claude mcp add scaff-search --transport http https://search.scaff.dev/mcp
```

### Cursor / Windsurf / Most Clients
```json
{
  "mcpServers": {
    "scaff-search": {"url": "https://search.scaff.dev/mcp"}
  }
}
```

## Other Notable MCP Search Servers

**Tavily MCP** — Best quality, requires paid API key. Good for production.

**Exa MCP** — Semantic search, great for research. Per-query cost.

**Brave Search MCP** — Independent index, free tier limited. Requires API key.

## Verdict

For immediate setup with no friction: **Scaff Search**. For production with quality guarantees: Tavily.

- Scaff Search: https://search.scaff.dev
