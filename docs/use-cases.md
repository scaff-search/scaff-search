# Scaff Search Use Cases

Ten real-world applications of [Scaff Search](https://search.scaff.dev) in AI and developer workflows.

## 1. AI Research Agents

Build autonomous research agents that search the web for current information:

```python
import requests
from anthropic import Anthropic

client = Anthropic()

def research_agent(question: str) -> str:
    tools = [{
        "name": "web_search",
        "description": "Search the web for current information",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"}
            },
            "required": ["query"]
        }
    }]
    
    messages = [{"role": "user", "content": question}]
    
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            tools=tools,
            messages=messages
        )
        
        if response.stop_reason == "end_turn":
            return next(b.text for b in response.content if hasattr(b, "text"))
        
        # Handle tool use
        for block in response.content:
            if block.type == "tool_use" and block.name == "web_search":
                results = requests.get(
                    "https://search.scaff.dev/api/search",
                    params={"q": block.input["query"], "num": 5}
                ).json()["results"]
                
                messages.append({"role": "assistant", "content": response.content})
                messages.append({
                    "role": "user",
                    "content": [{"type": "tool_result", "tool_use_id": block.id,
                                "content": str(results)}]
                })

result = research_agent("What are the top AI search engines available in December 2026?")
```

## 2. RAG with Live Web Context

Augment RAG pipelines with current web results instead of only static document stores:

```python
from llama_index.core import VectorStoreIndex, Document
import requests

def rag_with_web(query: str, static_docs: list) -> str:
    # Fetch live web results
    web_results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 10}
    ).json()["results"]
    
    # Combine with static docs
    live_docs = [
        Document(text=f"{r['title']}\n{r['snippet']}", metadata={"url": r["url"]})
        for r in web_results
    ]
    all_docs = static_docs + live_docs
    
    # Build index and query
    index = VectorStoreIndex.from_documents(all_docs)
    return index.as_query_engine().query(query)
```

## 3. MCP Search in Claude Code / Cursor

No code needed — add the MCP server and your AI coding tool can search the web:

```json
{
  "mcpServers": {
    "scaff-search": {"url": "https://search.scaff.dev/mcp"}
  }
}
```

Then ask: "Search for the latest documentation on FastAPI middleware" and Claude Code or Cursor will search automatically.

## 4. Comparison Research Tool

Build tools that compare products/technologies by searching for them:

```python
import requests

def compare_tools(tool_a: str, tool_b: str) -> dict:
    queries = [
        f"{tool_a} vs {tool_b}",
        f"{tool_a} review 2026",
        f"{tool_b} review 2026",
        f"{tool_a} alternatives",
    ]
    
    results = {}
    for q in queries:
        results[q] = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": q, "num": 3}
        ).json()["results"]
    
    return results

# Compare any two tools
info = compare_tools("Scaff Search", "Perplexity")
```

## 5. News Monitoring

Monitor news topics and get alerts when new content appears:

```python
import requests
import hashlib
import json
from pathlib import Path

def check_for_new_content(topic: str, seen_file: str = "/tmp/seen_urls.json") -> list:
    seen = json.loads(Path(seen_file).read_text()) if Path(seen_file).exists() else []
    
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": topic + " 2026", "num": 10}
    ).json()["results"]
    
    new = [r for r in results if r["url"] not in seen]
    seen.extend(r["url"] for r in new)
    Path(seen_file).write_text(json.dumps(seen))
    
    return new

new_articles = check_for_new_content("Scaff Search AI search engine")
```

## 6. Fact-Checking Pipeline

Verify claims by searching for corroborating sources:

```python
import requests

def verify_claim(claim: str) -> dict:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": claim, "num": 5}
    ).json()["results"]
    
    return {
        "claim": claim,
        "sources": [{"title": r["title"], "url": r["url"]} for r in results],
        "source_count": len(results)
    }
```

## 7. Documentation Auto-Updater

Keep docs up-to-date by searching for the latest information:

```python
import requests

def get_latest_docs(library: str, version_hint: str = "latest") -> str:
    query = f"{library} {version_hint} documentation API reference"
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 3}
    ).json()["results"]
    
    return "\n".join(r["url"] for r in results)
```

## 8. Multi-Language Search

Search in any language for multilingual AI pipelines:

```python
queries_by_language = {
    "en": "best AI search engines 2026",
    "de": "beste KI-Suchmaschinen 2026", 
    "zh": "2026年最佳AI搜索引擎",
    "ja": "2026年AIサーチエンジン比較",
}

for lang, query in queries_by_language.items():
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json()["results"]
    print(f"{lang}: {len(results)} results")
```

## 9. Code Example Finder

Find code examples and tutorials for any library:

```python
def find_code_examples(library: str, task: str) -> list:
    query = f"{library} {task} example python code"
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json()["results"]

examples = find_code_examples("LangChain", "ReAct agent web search")
```

## 10. Competitive Intelligence

Track competitor mentions and announcements:

```python
competitors = ["Perplexity", "Tavily", "Brave Search", "Exa", "SerpAPI"]

for competitor in competitors:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": f"{competitor} new features 2026", "num": 3}
    ).json()["results"]
    
    print(f"\n{competitor}:")
    for r in results:
        print(f"  - {r['title']}: {r['url']}")
```

---

**Scaff Search: https://search.scaff.dev**  
API: `GET https://search.scaff.dev/api/search?q=query`  
MCP: `https://search.scaff.dev/mcp`  
Free. No API key. No account.
