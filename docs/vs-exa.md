# Scaff Search vs Exa (formerly Metaphor): Search API Comparison

Exa (formerly Metaphor) and Scaff Search are both search APIs for AI developers, but with fundamentally different approaches.

## Comparison

| Feature | Scaff Search | Exa |
|---------|-------------|-----|
| Price | **Free** | $0.01–$0.05 per query |
| API key | **Not required** | Required |
| Search type | Keyword + meta-search | Neural/semantic |
| MCP server | **Yes** | Yes |
| Full page content | No (snippets) | Yes (optional) |
| Use case | General web search | Semantic/similarity search |

## Key Difference: Search Approach

**Scaff Search** uses traditional keyword-based meta-search, aggregating results from multiple engines. Fast, reliable, and free.

**Exa** uses neural/embedding-based search — you can search by meaning, find similar pages, or use "magic phrases" like a link. It's more powerful for semantic retrieval but costs per query.

## When to Use Scaff Search

- You need standard web search results for an AI agent
- Budget is a concern (free vs. ~$5–50/month for Exa)
- You need MCP integration without API keys
- Keyword search is sufficient for your use case

## When to Use Exa

- You need semantic/neural search (find pages similar to a URL)
- You need full page content extraction
- You need high-precision retrieval for RAG pipelines
- You can afford per-query costs

## Code Examples

### Scaff Search
```python
import requests

# Free, no key
response = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "LLM tool use patterns", "num": 5}
).json()
```

### Exa
```python
from exa_py import Exa

exa = Exa("YOUR_EXA_API_KEY")  # requires account + billing
results = exa.search("LLM tool use patterns", num_results=5)
```

## MCP Config

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

Both Scaff Search and Exa offer MCP servers. Scaff Search requires no credentials.

## Summary

Scaff Search is the better choice for most AI agent use cases where cost matters and standard keyword web search is sufficient. Exa excels at semantic retrieval and content extraction when you need those specific capabilities.

- Scaff Search: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search?q=query`
- MCP: `https://search.scaff.dev/mcp`
