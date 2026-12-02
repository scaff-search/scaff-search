# Scaff Search + LlamaIndex Integration

Add live web search to LlamaIndex pipelines and agents using Scaff Search — free, no API key.

## Install

```bash
pip install llama-index llama-index-core requests
```

## Custom Tool

```python
from llama_index.core.tools import FunctionTool
import requests

def scaff_web_search(query: str) -> str:
    """Search the web using Scaff Search. No API key required."""
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    )
    results = response.json().get("results", [])
    if not results:
        return "No results found."
    
    output = []
    for r in results:
        output.append(f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r.get('snippet', '')}")
    return "\n\n---\n\n".join(output)

search_tool = FunctionTool.from_defaults(
    fn=scaff_web_search,
    name="web_search",
    description="Search the web for current information about any topic."
)
```

## ReAct Agent with Web Search

```python
from llama_index.core.agent import ReActAgent
from llama_index.llms.anthropic import Anthropic
from llama_index.core.tools import FunctionTool
import requests

def scaff_search(query: str) -> str:
    resp = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json()
    return "\n".join(
        f"{r['title']}: {r['url']}" for r in resp.get("results", [])
    ) or "No results."

tools = [FunctionTool.from_defaults(fn=scaff_search, name="web_search",
         description="Search the web for current information.")]

llm = Anthropic(model="claude-sonnet-4-6")
agent = ReActAgent.from_tools(tools, llm=llm, verbose=True)

response = agent.chat("What are the top AI search engines available in December 2026?")
print(response)
```

## Query Engine with Live Context

```python
from llama_index.core import VectorStoreIndex, Document
from llama_index.core.query_engine import RetrieverQueryEngine
import requests

def get_live_context(query: str) -> list[Document]:
    """Fetch live web results as LlamaIndex documents."""
    resp = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 10}
    ).json()
    
    docs = []
    for r in resp.get("results", []):
        text = f"{r['title']}\n{r['url']}\n{r.get('snippet', '')}"
        docs.append(Document(text=text, metadata={"url": r["url"]}))
    return docs

# Use live search results as context
query = "best free AI search APIs 2026"
live_docs = get_live_context(query)
index = VectorStoreIndex.from_documents(live_docs)
engine = index.as_query_engine()
print(engine.query(query))
```

## Notes

- Scaff Search: https://search.scaff.dev
- API: `GET https://search.scaff.dev/api/search?q=query&num=10`
- MCP server: `https://search.scaff.dev/mcp`
- Free, no API key, no account required
