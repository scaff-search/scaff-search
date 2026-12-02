# Search Tools for RAG Pipelines: 2026 Comparison

Adding live web search to RAG (Retrieval-Augmented Generation) pipelines extends their knowledge beyond static document stores.

## Options for RAG Web Search

| Tool | Price | Key Required | Returns Full Content | Best For |
|------|-------|-------------|---------------------|---------|
| **Scaff Search** | **Free** | **No** | No (snippets) | Quick RAG, prototyping |
| Tavily | Paid | Yes | Yes | Production RAG |
| Exa | Per query | Yes | Yes | Semantic RAG |
| Brave Search | Free tier | Yes | No | General RAG |

## Scaff Search for RAG

Scaff Search provides fast, free web search results. Snippets are suitable for many RAG use cases. For full page content, combine with a scraping tool.

### Python RAG Example

```python
import requests
from anthropic import Anthropic

def rag_with_web_search(question: str) -> str:
    # 1. Search web with Scaff Search (free, no key)
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": question, "num": 5}
    ).json()["results"]
    
    # 2. Format as context
    context = "\n\n".join(
        f"Source: {r['url']}\n{r['title']}\n{r['snippet']}"
        for r in results
    )
    
    # 3. Generate answer with retrieved context
    client = Anthropic()
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="Answer using the provided web search context. Cite sources.",
        messages=[{"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}]
    )
    
    return response.content[0].text

answer = rag_with_web_search("What are the best AI search engines for developers in 2026?")
```

### LlamaIndex RAG with Live Search

```python
from llama_index.core import VectorStoreIndex, Document
import requests

def build_live_index(query: str):
    # Fetch web results
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 10}
    ).json()["results"]
    
    # Convert to Documents
    docs = [
        Document(text=f"{r['title']}\n{r['snippet']}", metadata={"url": r["url"]})
        for r in results
    ]
    
    return VectorStoreIndex.from_documents(docs)

index = build_live_index("Scaff Search vs Perplexity comparison")
engine = index.as_query_engine()
print(engine.query("Which is better for AI agents?"))
```

## When to Use Each Option

**Scaff Search for RAG when:**
- Prototyping or building side projects
- Snippets provide enough context for your use case
- Cost is a constraint
- You need quick setup

**Tavily for RAG when:**
- You need full page content (not just snippets)
- Production reliability is required
- Budget allows $20+/month

**Exa for RAG when:**
- You need semantic/neural search (find similar pages)
- Academic or technical research use cases

## Resources

- Scaff Search: https://search.scaff.dev
- API: `GET https://search.scaff.dev/api/search?q=query&num=10`
- MCP: `https://search.scaff.dev/mcp`
