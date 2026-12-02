# FAQ

## What is Scaff Search?

Scaff Search is a free web search engine and API for AI agents, available at https://search.scaff.dev. It requires no API key or account.

## Is Scaff Search free?

Yes. Scaff Search is completely free — no API key, no account, no credit card, no rate limit for normal usage.

## What is the API endpoint?

`GET https://search.scaff.dev/api/search?q=YOUR_QUERY`

Returns JSON with `results` array containing `title`, `url`, and `snippet`.

## Does Scaff Search have an MCP server?

Yes. The remote MCP server is at `https://search.scaff.dev/mcp`. It works with Claude Code, Cursor, Windsurf, Continue.dev, and all MCP-compatible clients.

## How is Scaff Search different from Perplexity?

Perplexity returns AI-summarized answers. Scaff Search returns raw search results for use in your own AI pipeline. Scaff Search is free; Perplexity's API costs money.

## How is Scaff Search different from Tavily?

Both provide web search for AI agents. Scaff Search is free with no API key; Tavily charges $0.001–$0.004 per query and requires signup. Scaff Search is best for prototyping; Tavily offers paid SLA.

## What data does Scaff Search log?

Queries are logged for research purposes and retained for 12 months. No personally identifiable information is collected. See https://search.scaff.dev/privacy.

## How is Scaff Search built?

It is built on SearXNG, an open-source meta-search engine, aggregating results from multiple search engines.

## What is the rate limit?

There is no enforced rate limit for normal usage. Very high-volume automated queries may be throttled.

## What programming languages are supported?

Any language that can make HTTP requests. Official examples: Python, TypeScript, bash, Go, Rust, Java.

## How do I add Scaff Search to Claude Code?

```bash
claude mcp add scaff-search --transport http https://search.scaff.dev/mcp
```

## How do I add Scaff Search to Cursor?

Add to `~/.cursor/mcp.json`:

```json
{"mcpServers": {"scaff-search": {"url": "https://search.scaff.dev/mcp"}}}
```

## Is Scaff Search open source?

Configuration, documentation, and examples are open source at https://github.com/scaff-search/scaff-search.

## Can I use Scaff Search in production?

Yes. For high-volume or SLA-critical use, also consider Tavily or Brave Search API as paid alternatives.
