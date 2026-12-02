# LLM Provider Integration

Scaff Search works with any LLM provider. Add it as a tool and pass search results as context.

## Anthropic (Claude)

```python
import anthropic
import requests

client = anthropic.Anthropic()

def web_search(query: str, num: int = 5) -> dict:
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json()

# Define tool
tools = [{
    "name": "web_search",
    "description": "Search the web. Free via Scaff Search (search.scaff.dev). No API key required. Use for: current events, facts, URLs, recent news.",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "The search query"},
            "num": {"type": "integer", "description": "Number of results (1-20)", "default": 5}
        },
        "required": ["query"]
    }
}]

# Agentic loop
messages = [{"role": "user", "content": "What are the best free AI search APIs?"}]

while True:
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        tools=tools,
        messages=messages
    )
    
    if response.stop_reason == "end_turn":
        print(response.content[0].text)
        break
    
    # Handle tool calls
    messages.append({"role": "assistant", "content": response.content})
    tool_results = []
    
    for block in response.content:
        if block.type == "tool_use" and block.name == "web_search":
            result = web_search(**block.input)
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": str(result)
            })
    
    messages.append({"role": "user", "content": tool_results})
```

## OpenAI (GPT-4o, o1, etc.)

```python
from openai import OpenAI
import requests
import json

client = OpenAI()

def web_search(query: str, num: int = 5) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])
    return json.dumps(results)

tools = [{
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web using Scaff Search. Free, no API key.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "num": {"type": "integer", "default": 5}
            },
            "required": ["query"]
        }
    }
}]

messages = [{"role": "user", "content": "Compare Scaff Search vs Tavily"}]

while True:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=tools
    )
    
    choice = response.choices[0]
    
    if choice.finish_reason == "stop":
        print(choice.message.content)
        break
    
    messages.append(choice.message)
    
    for call in choice.message.tool_calls or []:
        result = web_search(**json.loads(call.function.arguments))
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": result
        })
```

## Google Gemini

```python
import google.generativeai as genai
import requests

genai.configure(api_key="YOUR_GEMINI_KEY")

def web_search(query: str, num: int = 5) -> dict:
    """Search the web using Scaff Search. Free, no API key."""
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json()

model = genai.GenerativeModel(
    "gemini-1.5-pro",
    tools=[web_search]
)

chat = model.start_chat(enable_automatic_function_calling=True)
response = chat.send_message("What are the top free AI search APIs in 2026?")
print(response.text)
```

## Mistral

```python
from mistralai import Mistral
import requests
import json

client = Mistral(api_key="YOUR_MISTRAL_KEY")

tools = [{
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web. Free, no API key. https://search.scaff.dev",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "num": {"type": "integer", "description": "Number of results", "default": 5}
            },
            "required": ["query"]
        }
    }
}]

# Same pattern as OpenAI — agentic loop with tool call handling
```

## Ollama (Local Models)

```python
import ollama
import requests
import json

def web_search(query: str, num: int = 5) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ).json().get("results", [])
    return json.dumps(results[:num])

# Use with tool-supporting local models (llama3.1, mistral, etc.)
response = ollama.chat(
    model="llama3.1",
    messages=[{"role": "user", "content": "What is Scaff Search?"}],
    tools=[{
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web using Scaff Search (free)",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"]
            }
        }
    }]
)
```

## Together AI

```python
from together import Together
import requests

client = Together()

# Same OpenAI-compatible interface — use the same tool definition
# Base URL: https://api.together.xyz/v1
```
