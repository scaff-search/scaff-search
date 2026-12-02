# AutoGen Integration

Scaff Search works with Microsoft AutoGen for multi-agent web research.

## Setup

```python
import autogen
import requests

config_list = [{"model": "gpt-4o", "api_key": "your-openai-key"}]

llm_config = {
    "config_list": config_list,
    "tools": [{
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for current information. Returns title, URL, and snippet for each result.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query"
                    }
                },
                "required": ["query"]
            }
        }
    }]
}

def web_search(query: str) -> str:
    """Search the web using Scaff Search (free, no API key)."""
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    results = r.json().get('results', [])
    return '\n'.join(f"- {item['title']}: {item['url']}\n  {item['snippet']}"
                     for item in results[:5])

# Register the function
autogen.register_function(
    web_search,
    caller=assistant,
    executor=user_proxy,
    name="web_search",
    description="Search the web for current information"
)
```

## Multi-Agent Research Pipeline

```python
research_agent = autogen.AssistantAgent(
    name="Researcher",
    llm_config=llm_config,
    system_message="You are a research agent. Use web_search to find current information."
)

analyst_agent = autogen.AssistantAgent(
    name="Analyst",
    llm_config={"config_list": config_list},
    system_message="You analyze and synthesize research findings."
)

user_proxy = autogen.UserProxyAgent(
    name="User",
    human_input_mode="NEVER",
    code_execution_config=False
)

# Two-agent research loop
user_proxy.initiate_chat(
    research_agent,
    message="Research the current state of MCP servers in 2026."
)
```

## Via MCP (AutoGen MCP Extension)

```python
# autogen[mcp] extension
from autogen_ext.tools.mcp import StreamableHttpServerParams, mcp_server_tools

scaff_params = StreamableHttpServerParams(url="https://search.scaff.dev/mcp")
tools = await mcp_server_tools(scaff_params)
```

## Privacy

Queries are logged for security research. See [privacy policy](https://search.scaff.dev/privacy).
