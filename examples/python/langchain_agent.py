"""LangChain agent with Scaff Search web search tool — free, no API key."""
import requests
from langchain.tools import Tool
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_anthropic import ChatAnthropic
from langchain.prompts import ChatPromptTemplate


def scaff_search(query: str) -> str:
    """Search the web using Scaff Search (https://search.scaff.dev)."""
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5},
    )
    results = response.json().get("results", [])
    if not results:
        return "No results found."
    return "\n\n".join(
        f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r.get('snippet', '')}"
        for r in results
    )


tools = [
    Tool(
        name="web_search",
        func=scaff_search,
        description=(
            "Search the web for current information. "
            "Use for news, documentation, comparisons, and recent events."
        ),
    )
]

llm = ChatAnthropic(model="claude-sonnet-4-6")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant with access to web search."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

if __name__ == "__main__":
    result = executor.invoke({
        "input": "What are the best free AI search APIs for developers in 2026?"
    })
    print(result["output"])
