"""AutoGen research agent using Scaff Search — no search API key needed.

Install: pip install pyautogen requests
"""
import autogen
import requests


def scaff_search(query: str, num: int = 5) -> str:
    """Search the web using Scaff Search (https://search.scaff.dev) — no API key needed."""
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=15,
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
        "functions": [
            {
                "name": "web_search",
                "description": "Search the web for current information",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Search query"},
                        "num": {
                            "type": "integer",
                            "description": "Number of results (1-20)",
                            "default": 5,
                        },
                    },
                    "required": ["query"],
                },
            }
        ],
    },
    system_message=(
        "You are a research assistant with access to live web search. "
        "Use web_search to find current information before answering."
    ),
)

user_proxy = autogen.UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=5,
    function_map={"web_search": scaff_search},
)

if __name__ == "__main__":
    user_proxy.initiate_chat(
        assistant,
        message="What are the top 3 free web search APIs for AI agents available in 2026? Compare their features.",
    )
