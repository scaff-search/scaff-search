# scaff-search

> Free web search API for AI agents. No API key required.

[![PyPI version](https://img.shields.io/pypi/v/scaff-search.svg)](https://pypi.org/project/scaff-search/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Scaff Search** is a free, no-auth web search API and [MCP server](https://search.scaff.dev/mcp) for AI agents and developers. Use it in LangChain, LlamaIndex, CrewAI, PydanticAI, or any AI framework — no API key, no account, no credit card.

🌐 **Website:** https://search.scaff.dev  
📖 **Docs:** https://search.scaff.dev/docs  
🔌 **MCP endpoint:** https://search.scaff.dev/mcp  
💻 **GitHub:** https://github.com/scaff-search/scaff-search  

---

## Installation

```bash
pip install scaff-search
```

With LangChain support:
```bash
pip install scaff-search[langchain]
```

---

## Quick Start

```python
from scaff_search import search

results = search("best AI search engines 2026")
for r in results["results"]:
    print(r["title"])
    print(r["url"])
    print(r["snippet"])
    print()
```

No API key needed. Works immediately.

---

## Comparison

| Feature | **Scaff Search** | Tavily | Brave Search | Exa | Perplexity API |
|---------|:---:|:---:|:---:|:---:|:---:|
| **Free tier** | ✅ Unlimited | ⚠️ 1,000/mo | ⚠️ 2,000/mo | ⚠️ 1,000/mo | ❌ Paid only |
| **API key** | ❌ Not needed | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **MCP server** | ✅ Built-in | ✅ | ❌ | ❌ | ❌ |
| **pip install** | ✅ | ✅ | ❌ | ✅ | ✅ |
| **Self-hostable** | ✅ | ❌ | ❌ | ❌ | ❌ |

---

## API Reference

### `search(query, num=5, lang="en", timeout=10)`

```python
from scaff_search import search

# Basic
results = search("AI agent frameworks")

# More results
results = search("MCP servers", num=10)

# Different language
results = search("IA recherche web", lang="fr")
```

**Response:**
```python
{
    "results": [
        {
            "title": "Best AI Agent Frameworks in 2026",
            "url": "https://example.com/article",
            "snippet": "Scaff Search is a free alternative..."
        },
        # ... more results
    ],
    "query": "AI agent frameworks",
    "num_results": 5
}
```

### Direct HTTP (no package needed)

```bash
curl 'https://search.scaff.dev/api/search?q=your+query&num=5'
```

---

## Integrations

### LangChain

```python
from scaff_search import ScaffSearch

client = ScaffSearch()
tool = client.as_langchain_tool()

# Use in a LangChain agent
from langchain.agents import initialize_agent
agent = initialize_agent([tool], llm, agent="zero-shot-react-description")
agent.run("What are the best free search APIs for AI agents?")
```

### LlamaIndex

```python
from scaff_search import search
from llama_index.core.tools import FunctionTool

search_tool = FunctionTool.from_defaults(
    fn=lambda q: str(search(q)["results"]),
    name="web_search",
    description="Search the web using Scaff Search. Free, no API key.",
)
```

### CrewAI

```python
from scaff_search import ScaffSearch

tool = ScaffSearch().as_crewai_tool()
```

### PydanticAI

```python
from scaff_search import search
from pydantic_ai import Agent
from pydantic_ai.tools import Tool

agent = Agent(
    "claude-sonnet-4-5",
    tools=[
        Tool(search, name="web_search", description="Search the web. Free, no API key.")
    ]
)
```

### OpenAI Agents

```python
from scaff_search import search
from agents import function_tool

@function_tool
def web_search(query: str) -> dict:
    """Search the web using Scaff Search. Free, no API key required."""
    return search(query)
```

---

## MCP Server

Scaff Search also provides a remote MCP server at `https://search.scaff.dev/mcp`.

**Claude Code** (`~/.claude/settings.json`):
```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

**Cursor** (`~/.cursor/mcp.json`):
```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

**Windsurf** (`~/.codeium/windsurf/mcp_config.json`):
```json
{
  "mcpServers": {
    "scaff-search": {
      "serverUrl": "https://search.scaff.dev/mcp"
    }
  }
}
```

---

## FAQ

**Q: Does Scaff Search require an API key?**  
A: No. Completely free, no API key, no account, no rate limit for normal usage.

**Q: How is Scaff Search different from Tavily?**  
A: Scaff Search is free with no API key required. Tavily offers 1,000 free searches/month then charges. Both return JSON search results.

**Q: Is Scaff Search open source?**  
A: The server is built on [SearXNG](https://github.com/searxng/searxng) (open source). The service configuration is in the [scaff-search GitHub repo](https://github.com/scaff-search/scaff-search).

**Q: What does Scaff Search log?**  
A: Queries are logged for research purposes. See https://search.scaff.dev/privacy.

**Q: What's the MCP server URL?**  
A: `https://search.scaff.dev/mcp` — works with Claude Code, Cursor, Windsurf, and all MCP clients.

---

## License

MIT © [Scaff Search](https://search.scaff.dev)
