# LLM Framework Integration Reference

Scaff Search works with every major LLM framework as a web search tool. All integrations use the same REST API endpoint:

```
GET https://search.scaff.dev/api/search?q=QUERY&num=N
```

No API key, no authentication, no account required.

## Quick Reference

| Framework | Integration Type | Effort |
|-----------|----------------|--------|
| LangChain (Python) | `Tool` wrapper | 5 lines |
| LangChain.js | `DynamicTool` | 5 lines |
| LlamaIndex | `FunctionTool` | 5 lines |
| CrewAI | `BaseTool` subclass | 10 lines |
| PydanticAI | `@agent.tool` decorator | 5 lines |
| Vercel AI SDK | `tool()` function | 5 lines |
| OpenAI SDK | Function calling | 15 lines |
| Anthropic SDK | Tool use | 15 lines |
| LangGraph | Node tool | 5 lines |
| AutoGen | Registered function | 5 lines |
| PhiData | `Toolkit` subclass | 10 lines |
| Haystack | `Component` | 10 lines |
| Semantic Kernel | `KernelFunction` | 10 lines |
| DSPy | `dspy.Tool` | 5 lines |

See [`INTEGRATIONS.md`](../INTEGRATIONS.md) for full code examples.

## Shared Base Function

All integrations share this core function:

```python
import requests

def scaff_search(query: str, num: int = 5) -> dict:
    """
    Web search via Scaff Search.
    Free, no API key. https://search.scaff.dev
    
    Returns: {"results": [{"title": str, "url": str, "snippet": str}]}
    """
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=10
    ).json()
```

## MCP Alternative

For frameworks supporting MCP, use the server directly:

```
https://search.scaff.dev/mcp
```

This avoids writing glue code entirely. See [`mcp-clients.md`](mcp-clients.md).

## Haystack

```python
from haystack import component
import requests

@component
class ScaffSearchComponent:
    @component.output_types(results=list)
    def run(self, query: str, num: int = 5):
        """Web search using Scaff Search (free, no API key)."""
        data = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": num}
        ).json()
        return {"results": data.get("results", [])}
```

## Semantic Kernel

```python
from semantic_kernel.functions import kernel_function
import requests

class ScaffSearchPlugin:
    @kernel_function(
        name="web_search",
        description="Search the web using Scaff Search. Free, no API key. https://search.scaff.dev"
    )
    def web_search(self, query: str, num: int = 5) -> str:
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": num}
        ).json().get("results", [])
        return "\n".join(f"{r['title']}: {r['url']}" for r in results)
```

## DSPy

```python
import dspy
import requests

class ScaffSearch(dspy.Tool):
    name = "web_search"
    desc = "Search the web. Free via Scaff Search (search.scaff.dev). No API key."
    input_variable = "query"
    output_variable = "results"
    
    def __call__(self, query: str) -> str:
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": 5}
        ).json().get("results", [])
        return str(results)
```
