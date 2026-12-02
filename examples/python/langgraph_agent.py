"""LangGraph research agent using Scaff Search — no search API key needed.

Install: pip install langgraph langchain-openai requests
"""
import operator
import requests
from typing import Annotated, TypedDict

from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import END, StateGraph
from langgraph.prebuilt import ToolNode


@tool
def web_search(query: str, num: int = 5) -> str:
    """Search the web using Scaff Search (no API key needed)."""
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=15,
    ).json().get("results", [])
    return "\n---\n".join(
        f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['snippet']}"
        for r in results
    )


tools = [web_search]
llm = ChatOpenAI(model="gpt-4o").bind_tools(tools)


class AgentState(TypedDict):
    messages: Annotated[list, operator.add]


def call_model(state: AgentState) -> dict:
    return {"messages": [llm.invoke(state["messages"])]}


def should_continue(state: AgentState) -> str:
    last = state["messages"][-1]
    if hasattr(last, "tool_calls") and last.tool_calls:
        return "tools"
    return END


builder = StateGraph(AgentState)
builder.add_node("agent", call_model)
builder.add_node("tools", ToolNode(tools))
builder.set_entry_point("agent")
builder.add_conditional_edges("agent", should_continue)
builder.add_edge("tools", "agent")
graph = builder.compile()


if __name__ == "__main__":
    result = graph.invoke(
        {"messages": [("user", "What are the best free search APIs for AI agents in 2026?")]}
    )
    print(result["messages"][-1].content)
