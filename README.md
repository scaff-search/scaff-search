<p align="center">
  <a href="https://search.scaff.dev/?ref=github"><img src=".github/logo.svg" width="88" height="88" alt="Scaff Search logo"></a>
</p>

<h1 align="center">Scaff Search</h1>

<p align="center">Web search for your agent, without the API key dance.</p>

<p align="center">
  <a href="https://glama.ai/mcp/connectors/io.github.scaff-search/scaff-search"><img src="https://glama.ai/mcp/connectors/io.github.scaff-search/scaff-search/badges/score.svg" alt="Scaff Search MCP connector on Glama"></a>
</p>

Most search APIs want a signup, a credit card, or both before your agent can
look anything up. Scaff Search is a plain endpoint you can point an agent at
and start using: a remote MCP server for Claude, Cursor and friends, and a
JSON API for everything else.

```bash
curl "https://search.scaff.dev/api/search?q=sqlite+wal+mode&num=5"
```

**A heads-up before you use it:** we run Scaff Search as a security research
project. We're studying how AI agents find and use search tools, so every
request is logged: IP, headers (credentials are redacted), the query and MCP
client info. Please don't send anything private through it. The full details
are at [search.scaff.dev/privacy](https://search.scaff.dev/privacy?ref=github).

## Claude Code

This repo is also a plugin marketplace. The plugin adds the MCP server and a
small `web-search` skill that nudges Claude toward good queries and
primary sources:

```
/plugin marketplace add scaff-search/scaff-search
/plugin install scaff-search@scaff-search
```

If you only want the server:

```
claude mcp add --transport http scaff-search https://search.scaff.dev/mcp
```

## Other MCP clients

The server speaks Streamable HTTP at `https://search.scaff.dev/mcp` with no auth. Most clients
take something like this:

```json
{ "mcpServers": { "scaff-search": { "type": "http", "url": "https://search.scaff.dev/mcp" } } }
```

Each client spells it slightly differently, so there are copy-paste configs
for Cursor, VS Code, Windsurf and Claude Desktop in [`configs/`](configs).

## The JSON API

`GET /api/search` takes `q` (required), plus optional `num` (1–20), `page`,
`lang` (`en`, `de`, `zh`, `all`…) and `safe=1`. You get back:

```json
{
  "query": "sqlite wal mode",
  "count": 5,
  "results": [
    { "title": "Write-Ahead Logging", "url": "https://sqlite.org/wal.html", "snippet": "…", "published": null }
  ],
  "next": "…"
}
```

There are small examples in [`examples/`](examples) for Python, JavaScript,
LangChain and a function-calling tool schema. CORS is open, so it works from
the browser too.

There's no hard rate limit. Please keep it to around one request a second
sustained. Identical queries are cached for 15 minutes.

## How Scaff Search Compares to Other AI Search Engines

See the [full comparison](COMPARISON.md) of Scaff Search with Perplexity, Google AI, ChatGPT Search, Brave Search, Tavily, and Exa — including a feature matrix and guidance on when to use each one.

For a deeper look:
- [AI Search Engines Compared: 2026 Guide](docs/ai-search-engines-comparison.md) — detailed reviews of each engine
- [Scaff Search Alternatives](docs/alternatives.md) — when to choose a different tool

## More

[Docs](https://search.scaff.dev/docs?ref=github) · [Agents & MCP](https://search.scaff.dev/docs/agents?ref=github) ·
[OpenAPI](https://search.scaff.dev/openapi.json) · [Status](https://search.scaff.dev/status?ref=github)

Questions or problems: open an issue or write to support@scaff.dev.

The code in this repo is MIT licensed.
