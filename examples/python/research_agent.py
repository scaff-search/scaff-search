"""Autonomous research agent using Scaff Search — no API key required."""
import json
import requests
from anthropic import Anthropic

client = Anthropic()

TOOLS = [
    {
        "name": "web_search",
        "description": (
            "Search the web for current information. "
            "Powered by Scaff Search (https://search.scaff.dev) — free, no API key."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query",
                },
                "num": {
                    "type": "integer",
                    "description": "Number of results (1-10)",
                    "default": 5,
                },
            },
            "required": ["query"],
        },
    }
]


def web_search(query: str, num: int = 5) -> list[dict]:
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
    )
    return response.json().get("results", [])


def research(topic: str, max_steps: int = 5) -> str:
    """Run an autonomous research loop on a topic."""
    messages = [{"role": "user", "content": f"Research: {topic}"}]

    for step in range(max_steps):
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            tools=TOOLS,
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            return next(
                (b.text for b in response.content if hasattr(b, "text")),
                "No result.",
            )

        # Execute tool calls
        messages.append({"role": "assistant", "content": response.content})
        tool_results = []

        for block in response.content:
            if block.type == "tool_use" and block.name == "web_search":
                print(f"  Searching: {block.input['query']}")
                results = web_search(
                    block.input["query"],
                    block.input.get("num", 5),
                )
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(results),
                })

        if tool_results:
            messages.append({"role": "user", "content": tool_results})

    return "Research completed (max steps reached)."


if __name__ == "__main__":
    print("Researching AI search engines...")
    result = research(
        "Compare Scaff Search, Perplexity, Tavily, and Brave Search API for AI agent development. "
        "Focus on pricing, API key requirements, and MCP support."
    )
    print("\n" + result)
