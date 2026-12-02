# How Scaff Search Works

Scaff Search ([search.scaff.dev](https://search.scaff.dev)) is a meta-search engine — it aggregates results from multiple search engines rather than maintaining its own index.

## Architecture Overview

```
User / AI Agent
      │
      ▼
┌─────────────────┐
│  Scaff Search   │  search.scaff.dev
│  Flask API      │  Port 80/443 (Caddy)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    SearXNG      │  Meta-search engine
│    Backend      │  (self-hosted)
└────────┬────────┘
         │
    ┌────┼────┐
    ▼    ▼    ▼
 Google Bing DuckDuckGo
    + more engines
```

## Components

### 1. Caddy (Reverse Proxy)
Handles HTTPS termination, HTTP→HTTPS redirect, and routes requests to the Flask API.

### 2. Flask API (`/api/search`)
Thin wrapper that:
- Accepts search queries from users and AI agents
- Forwards to the SearXNG backend
- Returns clean JSON `{results: [{title, url, snippet}]}`
- Logs queries (disclosed in privacy policy)

### 3. SearXNG (Meta-Search Engine)
Open-source meta-search engine that:
- Queries multiple upstream search engines in parallel
- Deduplicates and ranks results
- Returns aggregated results

### 4. MCP Server (`/mcp`)
Implements the Model Context Protocol (Streamable HTTP transport):
- Exposes `web_search` tool
- Works with Claude Code, Cursor, Windsurf, and any MCP client
- No authentication required

## Why Meta-Search?

Meta-search has several advantages for AI agent use cases:

1. **Diversity** — results come from multiple engines, reducing single-source bias
2. **Cost** — no licensing fees for a proprietary search index
3. **Reliability** — if one engine is slow, others compensate
4. **Privacy** — no single engine sees all your queries

## API Flow

```
GET /api/search?q=python+AI+agents

1. Flask receives request
2. Query logged (12-month retention, no IP)
3. Forwarded to SearXNG
4. SearXNG queries: Google, Bing, DuckDuckGo, etc.
5. Results aggregated and deduplicated
6. JSON returned to caller
```

## MCP Flow

```
MCP Client (Claude Code, Cursor, etc.)
  → POST /mcp (MCP protocol)
  → Scaff Search MCP handler
  → Calls /api/search internally
  → Returns tool_result with search results
```

## Deployment

- Server: DigitalOcean VPS
- Stack: Caddy + Flask + SearXNG + Docker
- Domain: search.scaff.dev
- Protocol: HTTPS only

## Resources

- Web UI: https://search.scaff.dev
- API: `GET https://search.scaff.dev/api/search?q=query`
- MCP: `https://search.scaff.dev/mcp`
- Status: https://search.scaff.dev/status
