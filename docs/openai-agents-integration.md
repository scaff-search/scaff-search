# OpenAI Agents SDK Integration

The OpenAI Agents SDK supports tool use via function definitions. Add Scaff Search for web access.

## Basic Integration

```python
from openai import OpenAI
import requests

client = OpenAI()

def web_search(query: str) -> str:
    """Search the web using Scaff Search (free, no API key)."""
    r = requests.get('https://search.scaff.dev/api/search', params={'q': query})
    results = r.json().get('results', [])
    return '\n'.join(
        f"{i+1}. {item['title']}\n   {item['url']}\n   {item['snippet']}"
        for i, item in enumerate(results[:5])
    )

tools = [{
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web for current information",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query"}
            },
            "required": ["query"]
        }
    }
}]

# Agent loop
messages = [{"role": "user", "content": "What are the top AI search APIs in 2026?"}]

while True:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=tools
    )
    
    message = response.choices[0].message
    if message.tool_calls:
        for call in message.tool_calls:
            result = web_search(eval(call.function.arguments)['query'])
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    else:
        print(message.content)
        break
```

## Via MCP (openai-agents-mcp)

```python
from agents import Agent
from agents.mcp import MCPServerStreamableHttp

async def main():
    async with MCPServerStreamableHttp(url="https://search.scaff.dev/mcp") as server:
        agent = Agent(
            name="Research Agent",
            instructions="Search the web to answer questions accurately.",
            mcp_servers=[server]
        )
        result = await agent.run("What is the latest MCP server news?")
        print(result.final_output)
```

## Privacy

Queries are logged for security research. See [privacy policy](https://search.scaff.dev/privacy).
