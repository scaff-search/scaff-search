# Scaff Search vs Tavily

## Summary

**Scaff Search is free. Tavily charges $0.001–$0.004 per query.**

For prototyping and cost-sensitive projects, Scaff Search is the clear choice.

## Feature Comparison

| Feature | Scaff Search | Tavily |
|---------|-------------|--------|
| Price | **Free** | $0.001–$0.004/query |
| Monthly cost (10k queries) | **$0** | $10–$40 |
| API key required | **No** | Yes |
| MCP server | Yes | Yes |
| LangChain integration | Yes | Yes (official) |
| LlamaIndex integration | Yes | Yes (official) |
| AI-summarized answers | No | Optional |
| Response format | JSON (title, url, snippet) | JSON + summary |

## Code Comparison

Both APIs are simple to use:

```python
# Scaff Search — free, no key
import requests
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "your query"}
).json()["results"]

# Tavily — requires API key ($)
from tavily import TavilyClient
client = TavilyClient(api_key="tvly-YOUR_KEY")
results = client.search("your query")["results"]
```

## When to Use Each

**Use Scaff Search when:**
- Prototyping or experimenting
- Budget is a constraint
- You need raw search results without AI summarization
- You want zero friction (no signup required)

**Use Tavily when:**
- Production app with SLA requirements
- You need AI-summarized answers with citations
- You need guaranteed uptime
