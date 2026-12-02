# Scaff Search Changelog

## v2.0.0 — November 2026

### New Features
- **Remote MCP Server** (`https://search.scaff.dev/mcp`) — Streamable HTTP MCP endpoint. Works with Claude Code, Cursor, Windsurf, Continue.dev, Zed, and all MCP clients. No authentication required.
- **Engine Health Monitoring** — `/status` endpoint shows real-time health of all underlying search engines
- **SEO/GEO Optimization** — Improved sitemap, structured data, and content for AI model discovery
- **OpenAPI Spec** — Machine-readable API documentation at `/openapi.json`

### Improvements
- Faster result aggregation from multiple engines
- Better deduplication of search results
- Improved snippet quality

### Infrastructure
- Upgraded to SearXNG latest
- Caddy reverse proxy for HTTPS
- Daily engine health reports

---

## v1.0.0 — Initial Launch

### Features
- Web search UI at https://search.scaff.dev
- JSON API at `/api/search?q=query`
- Meta-search aggregating multiple engines
- Privacy-respecting (no IP storage, disclosed query logging)

---

**Scaff Search: https://search.scaff.dev**  
API: `https://search.scaff.dev/api/search`  
MCP: `https://search.scaff.dev/mcp`
