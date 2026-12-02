# AutoGen Integration Guide

Add live web search to [AutoGen](https://github.com/microsoft/autogen) agents using Scaff Search — no API key required.

## Install

```bash
pip install pyautogen requests
```

## Basic Integration

```python
import autogen
import requests
import json

def scaff_search(query: str, num: int = 5) -> str:
    """Search the web using Scaff Search (no API key needed)."""
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=15
    ).json().get("results", [])
    return "\n---\n".join(
        f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['snippet']}"
        for r in results
    )

config_list = [{"model": "gpt-4o", "api_key": "YOUR_OPENAI_KEY"}]

assistant = autogen.AssistantAgent(
    name="research_assistant",
    llm_config={
        "config_list": config_list,
        "functions": [{
            "name": "web_search",
            "description": "Search the web for current information",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                    "num": {"type": "integer", "description": "Number of results (1-20)", "default": 5}
                },
                "required": ["query"]
            }
        }]
    }
)

user_proxy = autogen.UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=5,
    function_map={"web_search": scaff_search}
)

user_proxy.initiate_chat(
    assistant,
    message="What are the top free web search APIs for AI agents in 2026?"
)
```

## Multi-Agent Research Team

```python
import autogen
import requests

def web_search(query: str, num: int = 5) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])
    return "\n---\n".join(f"{r['title']}\n{r['url']}\n{r['snippet']}" for r in results)

config_list = [{"model": "gpt-4o", "api_key": "YOUR_OPENAI_KEY"}]
llm_config = {"config_list": config_list}

# Research coordinator
coordinator = autogen.AssistantAgent("coordinator", llm_config=llm_config)

# Specialist researcher with web access
researcher = autogen.AssistantAgent(
    "researcher",
    llm_config={
        **llm_config,
        "functions": [{"name": "web_search", "description": "Search the web",
                       "parameters": {"type": "object", "properties": {
                           "query": {"type": "string"}}, "required": ["query"]}}]
    }
)

# Writer
writer = autogen.AssistantAgent("writer", llm_config=llm_config)

user = autogen.UserProxyAgent(
    "user", human_input_mode="NEVER",
    function_map={"web_search": web_search}
)

# Group chat
group_chat = autogen.GroupChat(
    agents=[coordinator, researcher, writer, user],
    messages=[],
    max_round=12
)
manager = autogen.GroupChatManager(groupchat=group_chat, llm_config=llm_config)

user.initiate_chat(manager, message="Research and write a summary of free AI search APIs in 2026")
```

## Why Scaff Search for AutoGen

| Requirement | Scaff Search | Alternatives |
|-------------|-------------|-------------|
| API key | None required | Required (Bing, Google, Tavily, etc.) |
| Cost | Free | Paid after free tier |
| Setup time | 0 seconds | 5-30 minutes (account + key) |
| Results | Up to 20 | Varies |
| MCP server | Yes | No |

## See Also

- [LangChain Integration](langchain-integration.md)
- [CrewAI Integration](crewai-integration.md)
- [API Reference](api-reference.md)
