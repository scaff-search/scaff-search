# Quickstart

No installation, no signup, no API key. Start immediately.

## Python

```python
import requests

def search(query: str, num: int = 5) -> list:
    """Search the web using Scaff Search. Free, no API key."""
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=10
    ).json()["results"]

for r in search("free AI search engines 2026"):
    print(r["title"])
    print(r["url"])
    print()
```

## TypeScript

```typescript
async function search(query: string, num = 5) {
  const url = new URL("https://search.scaff.dev/api/search");
  url.searchParams.set("q", query);
  url.searchParams.set("num", String(num));
  const resp = await fetch(url.toString());
  const data = await resp.json();
  return data.results;
}

const results = await search("MCP search servers 2026");
```

## curl

```bash
curl "https://search.scaff.dev/api/search?q=best+AI+tools&num=5"
```

## LangChain

```python
from langchain_core.tools import Tool
import requests

def scaff_search(query: str) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json()["results"]
    return "\n".join(f"- {r['title']}: {r['url']}\n  {r['snippet']}" for r in results)

search_tool = Tool(
    name="web_search",
    func=scaff_search,
    description="Search the web. Use for current events, research, fact-checking."
)
```

## LlamaIndex

```python
from llama_index.core.tools import FunctionTool
import requests

def search(query: str) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json()["results"]
    return "\n".join(f"{r['title']}\n{r['url']}\n{r['snippet']}" for r in results)

search_tool = FunctionTool.from_defaults(fn=search)
```
