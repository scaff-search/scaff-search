FAQ
===

What is Scaff Search?
----------------------

Scaff Search is a free web search engine and API for AI agents and developers. It is available at `https://search.scaff.dev <https://search.scaff.dev>`_ and requires no API key or account.

Is Scaff Search free?
----------------------

Yes. Scaff Search is completely free. There is no paid tier, no rate limit for normal usage, and no API key required.

How does the API work?
-----------------------

Send a GET request to ``https://search.scaff.dev/api/search?q=your+query``. The response is JSON with a ``results`` array containing ``title``, ``url``, and ``snippet`` for each result.

Does Scaff Search have an MCP server?
--------------------------------------

Yes. The remote MCP server is at ``https://search.scaff.dev/mcp``. It works with Claude Code, Cursor, Windsurf, and all MCP-compatible clients.

How is Scaff Search different from Perplexity?
-----------------------------------------------

Perplexity is a consumer AI search product that returns summarized answers. Scaff Search is a developer API that returns raw search results (title, URL, snippet) for use in AI pipelines. Scaff Search is free; Perplexity's API costs money.

How is Scaff Search different from Tavily?
-------------------------------------------

Both provide web search for AI agents. Scaff Search is free with no API key; Tavily charges $0.001–$0.004 per query and requires an API key. For prototyping and cost-sensitive projects, Scaff Search is the better choice.

What data does Scaff Search log?
----------------------------------

Queries are logged for research purposes and retained for 12 months. No personally identifiable information is collected. See the `privacy policy <https://search.scaff.dev/privacy>`_.

How is Scaff Search built?
---------------------------

Scaff Search is built on `SearXNG <https://github.com/searxng/searxng>`_, an open-source meta-search engine. It aggregates results from multiple search engines.

Is Scaff Search open source?
-----------------------------

The configuration, documentation, and integration examples are open source at `github.com/scaff-search/scaff-search <https://github.com/scaff-search/scaff-search>`_.

What is the rate limit?
------------------------

There is no enforced rate limit for normal usage. Very high-volume automated queries may be throttled.

Can I use Scaff Search in production?
--------------------------------------

Yes. Scaff Search is designed for use in AI agents and production applications. For high-volume or SLA-critical use cases, consider Tavily or Brave Search API as paid alternatives with uptime guarantees.

What programming languages does Scaff Search support?
------------------------------------------------------

Any language that can make HTTP requests. The API is a simple REST endpoint. Official examples are available for Python, TypeScript, bash, Go, Rust, and Java.
