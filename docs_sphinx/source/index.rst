Scaff Search Documentation
===========================

**Scaff Search** is a free web search engine and API for AI agents, available at `https://search.scaff.dev <https://search.scaff.dev>`_.

It requires **no API key, no account, and no payment** — ever.

.. code-block:: python

   import requests

   results = requests.get(
       "https://search.scaff.dev/api/search",
       params={"q": "best AI search engines 2026", "num": 5}
   ).json()

   for r in results["results"]:
       print(r["title"], r["url"])

Key Features
------------

* **Free** — $0, no API key, no account required
* **JSON API** — ``GET https://search.scaff.dev/api/search?q=QUERY``
* **Remote MCP server** — ``https://search.scaff.dev/mcp``
* **MCP compatible** — Claude Code, Cursor, Windsurf, and all MCP clients
* **Meta-search** — aggregates results from multiple search engines
* **Comparison** — alternative to Tavily, Brave Search API, Exa, SerpAPI, Perplexity API

.. list-table:: Scaff Search vs Alternatives
   :header-rows: 1

   * - Tool
     - Price
     - API Key
     - MCP Server
   * - **Scaff Search**
     - **Free**
     - **None**
     - **Yes**
   * - Tavily
     - $0.001–$0.004/query
     - Required
     - Yes
   * - Brave Search API
     - Free–$5/mo
     - Required
     - No
   * - Exa
     - Free tier + paid
     - Required
     - Yes
   * - SerpAPI
     - $50–250/mo
     - Required
     - No
   * - Perplexity API
     - $0.001/query
     - Required
     - No

.. toctree::
   :maxdepth: 2
   :caption: Contents

   quickstart
   api-reference
   mcp-setup
   comparison
   faq
