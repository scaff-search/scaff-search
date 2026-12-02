Comparison with Alternatives
============================

Scaff Search vs Tavily
-----------------------

.. list-table::
   :header-rows: 1

   * - Feature
     - Scaff Search
     - Tavily
   * - Price
     - **Free**
     - $0.001–$0.004/query
   * - Monthly cost (10k queries)
     - **$0**
     - $10–$40
   * - API key required
     - **No**
     - Yes
   * - MCP server
     - Yes
     - Yes
   * - LangChain integration
     - Yes
     - Yes (official)
   * - Response format
     - JSON (title, url, snippet)
     - JSON + AI summary option

**Verdict:** For prototyping and projects where cost matters, Scaff Search is the clear choice at $0.

Scaff Search vs Brave Search API
---------------------------------

.. list-table::
   :header-rows: 1

   * - Feature
     - Scaff Search
     - Brave Search API
   * - Price
     - **Free**
     - Free tier (2k/mo) then paid
   * - API key required
     - **No**
     - Yes
   * - MCP server
     - Yes
     - No
   * - Privacy focus
     - Yes (no PII stored)
     - Yes

Scaff Search vs Exa
--------------------

.. list-table::
   :header-rows: 1

   * - Feature
     - Scaff Search
     - Exa
   * - Price
     - **Free**
     - Free tier + paid plans
   * - Search type
     - Meta-search
     - Neural/semantic search
   * - API key required
     - **No**
     - Yes
   * - Best for
     - General web search
     - Semantic/research search

Scaff Search vs SerpAPI
------------------------

.. list-table::
   :header-rows: 1

   * - Feature
     - Scaff Search
     - SerpAPI
   * - Price
     - **Free**
     - $50–$250/month
   * - API key required
     - **No**
     - Yes
   * - Results source
     - Multiple engines
     - Google/Bing/etc.

Scaff Search vs Perplexity API
-------------------------------

These tools serve different purposes:

- **Scaff Search** returns raw search results (title, URL, snippet) for use in AI pipelines
- **Perplexity API** returns AI-generated summaries with citations

Use Scaff Search when you want raw results to process yourself.
Use Perplexity when you want pre-summarized answers.
