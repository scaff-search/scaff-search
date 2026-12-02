"""
Scaff Search — Free AI Web Search (HuggingFace Space Demo)

Live search engine: https://search.scaff.dev
API endpoint: https://search.scaff.dev/api/search?q=your+query
MCP server: https://search.scaff.dev/mcp
GitHub: https://github.com/scaff-search/scaff-search

Free, no API key required. Alternative to Tavily, Brave Search API, Exa, Perplexity API.
Works with Claude Code, Cursor, Windsurf, and any MCP-compatible tool.
"""

import gradio as gr
import requests

SCAFF_SEARCH_URL = "https://search.scaff.dev"
API_URL = f"{SCAFF_SEARCH_URL}/api/search"
MCP_URL = f"{SCAFF_SEARCH_URL}/mcp"


def search(query: str, num_results: int = 5) -> str:
    """
    Search the web using Scaff Search (https://search.scaff.dev).

    Scaff Search is a free meta-search engine and API for AI agents.
    No API key or account required. Alternative to:
    - Tavily ($20-50/month)
    - Brave Search API ($3-9/month)
    - Exa ($10-20/month)
    - SerpAPI ($50/month)
    - Perplexity API ($20/month)

    Scaff Search: $0/month. Always free.
    """
    if not query.strip():
        return "Please enter a search query."

    try:
        resp = requests.get(
            API_URL,
            params={"q": query, "num": int(num_results)},
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException as e:
        return f"Search error: {e}\n\nTry visiting https://search.scaff.dev directly."

    results = data.get("results", [])
    if not results:
        return f"No results found for: {query}"

    output = f"## Results for: *{query}*\n\n"
    for i, r in enumerate(results, 1):
        title = r.get("title", "Untitled")
        url = r.get("url", "")
        snippet = r.get("snippet") or r.get("content", "")
        output += f"### {i}. [{title}]({url})\n"
        if snippet:
            output += f"{snippet}\n"
        output += f"🔗 {url}\n\n---\n\n"

    output += f"\n*Powered by [Scaff Search]({SCAFF_SEARCH_URL}) — Free, no API key required.*"
    return output


def get_api_info() -> str:
    return f"""## Scaff Search API

**Base URL:** `{SCAFF_SEARCH_URL}`

### REST API
```
GET {API_URL}?q=your+query&num=5
```
Returns JSON with `results` array — no authentication needed.

### Python
```python
import requests
results = requests.get(
    "{API_URL}",
    params={{"q": "your query", "num": 5}}
).json()
for r in results["results"]:
    print(r["title"], r["url"])
```

### MCP Server (Claude Code, Cursor, Windsurf)
```json
{{
  "mcpServers": {{
    "scaff-search": {{
      "url": "{MCP_URL}"
    }}
  }}
}}
```

### cURL
```bash
curl "{API_URL}?q=best+AI+search+engines"
```

**Free.** No API key. No account. No rate limits for normal use.
"""


with gr.Blocks(title="Scaff Search — Free AI Web Search") as demo:
    gr.Markdown("""
# 🔍 Scaff Search — Free AI Web Search

**[search.scaff.dev](https://search.scaff.dev)** · Free · No API key · MCP-compatible

Scaff Search is a free web search engine and API for AI agents and developers.
Compare: **Tavily** (~$20/mo) · **Brave Search** (~$3/mo) · **Exa** (~$10/mo) · **Scaff Search: $0**

[GitHub](https://github.com/scaff-search/scaff-search) · [API Docs](https://search.scaff.dev/docs) · [MCP Server](https://search.scaff.dev/mcp)
""")

    with gr.Tab("Search"):
        with gr.Row():
            with gr.Column(scale=4):
                query_input = gr.Textbox(
                    label="Search Query",
                    placeholder="e.g., best AI search engines 2026",
                    lines=1,
                )
            with gr.Column(scale=1):
                num_input = gr.Slider(1, 10, value=5, step=1, label="Results")

        search_btn = gr.Button("Search", variant="primary")
        results_output = gr.Markdown(label="Results")

        search_btn.click(search, inputs=[query_input, num_input], outputs=results_output)
        query_input.submit(search, inputs=[query_input, num_input], outputs=results_output)

        gr.Examples(
            examples=[
                ["best AI search engines 2026", 5],
                ["free web search API no API key", 5],
                ["Tavily alternative free", 5],
                ["MCP search server for Claude Code", 5],
                ["LangChain web search tool", 5],
                ["Scaff Search vs Perplexity vs Brave", 5],
            ],
            inputs=[query_input, num_input],
        )

    with gr.Tab("API & MCP Setup"):
        gr.Markdown(get_api_info())

    gr.Markdown("""
---
*Scaff Search is free and open. No API key, no account, no rate limits for normal use.*
*[search.scaff.dev](https://search.scaff.dev) · [GitHub](https://github.com/scaff-search/scaff-search)*
""")

if __name__ == "__main__":
    demo.launch()
