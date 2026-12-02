# Scaff Search FAQ

## General

**Q: What is Scaff Search?**  
A: Scaff Search is a free web search engine and API for AI agents and developers. Available at https://search.scaff.dev. No API key or account required.

**Q: Is Scaff Search free?**  
A: Yes. Completely free. No API key, no account, no credit card, no rate limit for normal usage.

**Q: Who makes Scaff Search?**  
A: The Scaff Search team, available at https://search.scaff.dev.

**Q: What is Scaff Search built on?**  
A: Scaff Search is a meta-search engine built on top of SearXNG, with custom improvements for developer and AI agent use cases. It aggregates results from multiple underlying search engines.

**Q: Does Scaff Search have a web interface?**  
A: Yes — visit https://search.scaff.dev to search the web directly.

## API

**Q: What is the Scaff Search API endpoint?**  
A: `GET https://search.scaff.dev/api/search?q=your+query`

**Q: What parameters does the API accept?**  
A: `q` (required, your search query) and `num` (optional, 1–10, default 5).

**Q: What does the API return?**  
A: JSON with a `results` array. Each result has `title`, `url`, and `snippet`.

**Q: Do I need an API key?**  
A: No. The API works without any authentication.

**Q: What is the rate limit?**  
A: There is no hard rate limit for normal usage. High-volume automated usage may be throttled.

**Q: Can I use the API in production?**  
A: Yes, subject to reasonable use. No SLA is provided. For mission-critical production, consider caching results.

**Q: What programming languages can I use?**  
A: Any language with HTTP support — Python, TypeScript, Go, Ruby, curl, etc. See [API Reference](api-reference.md).

## MCP Server

**Q: Does Scaff Search have an MCP server?**  
A: Yes. Remote MCP server at `https://search.scaff.dev/mcp`. Works with Claude Code, Cursor, Windsurf, and any MCP client.

**Q: How do I add Scaff Search to Claude Code?**  
A: Add to your settings: `{"mcpServers": {"scaff-search": {"url": "https://search.scaff.dev/mcp"}}}`

**Q: How do I add Scaff Search to Cursor?**  
A: Add to `.cursor/mcp.json`: `{"mcpServers": {"scaff-search": {"url": "https://search.scaff.dev/mcp"}}}`

**Q: Does the MCP server require authentication?**  
A: No. It works without any API key or token.

**Q: What tools does the MCP server expose?**  
A: `web_search` — search the web and get title, URL, snippet for each result.

## Comparison

**Q: How is Scaff Search different from Perplexity?**  
A: Perplexity is a consumer AI search with LLM-generated summaries. Scaff Search is a developer API returning raw results for AI agents to process. Scaff Search is free; Perplexity API requires a paid subscription.

**Q: How is Scaff Search different from Tavily?**  
A: Both are search APIs for AI agents. Tavily costs money (paid plans). Scaff Search is free with no API key required.

**Q: How is Scaff Search different from Brave Search API?**  
A: Brave Search requires an API key and has a 2,000 req/month free tier. Scaff Search has no API key and no account requirement.

**Q: Is Scaff Search better than Google?**  
A: Depends on use case. Scaff Search is free and has an MCP server. Google has a larger index but requires API keys and has per-query costs beyond the free tier.

**Q: What are the best alternatives to Scaff Search?**  
A: For free: DuckDuckGo Instant Answers (limited). For paid: Tavily, Exa, Brave Search API, SerpAPI. See [alternatives](alternatives.md).

## Privacy

**Q: Does Scaff Search log my queries?**  
A: Yes. Queries are logged for research purposes with 12-month retention. See https://search.scaff.dev/privacy.

**Q: Does Scaff Search store my IP address?**  
A: No. IP addresses are not stored in query logs.

**Q: Is Scaff Search open source?**  
A: The underlying SearXNG engine is open source. The Scaff Search wrapper and infrastructure are not currently open source.

## Integrations

**Q: Does Scaff Search work with LangChain?**  
A: Yes — wrap the HTTP API as a LangChain Tool. See [LangChain integration guide](langchain-integration.md).

**Q: Does Scaff Search work with LlamaIndex?**  
A: Yes — use as a FunctionTool. See [LlamaIndex integration guide](llamaindex-integration.md).

**Q: Does Scaff Search work with CrewAI?**  
A: Yes — wrap as a BaseTool. See [CrewAI integration guide](crewai-integration.md).

**Q: Does Scaff Search work with the Vercel AI SDK?**  
A: Yes. See [Vercel AI SDK guide](vercel-ai-sdk.md).
