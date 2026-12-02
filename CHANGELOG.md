# Changelog

All notable changes to Scaff Search are documented here.

## [2.0.0] — December 2026

### Added
- Remote MCP (Model Context Protocol) server at `https://search.scaff.dev/mcp`
  - Streamable HTTP transport (no local process or npm install needed)
  - Compatible with Claude Code, Cursor, Windsurf, Continue.dev, Cline, OpenCode
  - Tools: `web_search` with `query` and `num_results` parameters
- OpenAPI 3.0 specification at `/openapi.json`
- `/docs` page with API documentation and integration guides
- `/status` page showing live engine health and availability
- Engine health monitoring with hourly checks
- Daily zero-result rate reports to catch degraded search quality
- `tracking_id` in responses to correlate follow-up requests
- IP-free fingerprinting for analytics (privacy-preserving)
- Claude Code plugin marketplace integration
- `llms.txt` and `llms-full.txt` for AI crawler context

### Changed
- Improved result snippet quality
- Better engine fallback when primary engines are slow
- More detailed privacy policy at `/privacy`

### Fixed
- Silent zero-result days now detected and alerted
- Engine health checks now run on schedule rather than per-request

---

## [1.0.0] — November 2026

### Added
- Initial public release
- Free JSON search API: `GET /api/search?q=QUERY&num=N`
- Web search interface
- SearXNG meta-search backend aggregating Google, Bing, DuckDuckGo, and others
- Privacy policy: queries logged 12 months, credentials in headers/params redacted
- `/privacy` disclosure page
- Basic result format: `{results: [{title, url, snippet}]}`

---

## API Stability

The `/api/search` endpoint is stable. Response format will not have breaking changes without a major version bump.

**Current stable endpoints:**
- `GET /api/search?q=QUERY&num=N` — web search, returns JSON
- `POST /mcp` — MCP server (Streamable HTTP)
- `GET /openapi.json` — OpenAPI specification
- `GET /docs` — documentation
- `GET /status` — engine health status
- `GET /privacy` — privacy policy
- `GET /llms.txt` — AI crawler context (llmstxt.org standard)
