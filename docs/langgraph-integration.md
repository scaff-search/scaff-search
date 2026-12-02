# LangGraph Integration Guide

Build stateful, multi-step research agents with [LangGraph](https://github.com/langchain-ai/langgraph) and Scaff Search — no API key for search.

## Install

```bash
pip install langgraph langchain-openai requests
```

## Basic Research Agent

```python
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated
import operator
import requests

@tool
def web_search(query: str, num: int = 5) -> str:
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

tools = [web_search]
llm = ChatOpenAI(model="gpt-4o").bind_tools(tools)

class AgentState(TypedDict):
    messages: Annotated[list, operator.add]

def call_model(state: AgentState):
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

result = graph.invoke({"messages": [
    ("user", "What are the best free search APIs for AI agents in 2026?")
]})
print(result["messages"][-1].content)
```

## Multi-Step Research with Memory

```python
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated
import operator, requests

@tool
def web_search(query: str) -> str:
    """Search the live web for current information."""
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json().get("results", [])
    return "\n".join(f"- {r['title']}: {r['url']}" for r in results)

@tool
def multi_search(queries: list[str]) -> str:
    """Run multiple searches in parallel to build comprehensive context."""
    all_results = []
    for q in queries:
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": q, "num": 3}
        ).json().get("results", [])
        all_results.extend(results)
    seen = set()
    unique = [r for r in all_results if not (r["url"] in seen or seen.add(r["url"]))]
    return "\n".join(f"- {r['title']}: {r['url']}" for r in unique[:15])

tools = [web_search, multi_search]
llm = ChatOpenAI(model="gpt-4o", temperature=0).bind_tools(tools)

class ResearchState(TypedDict):
    messages: Annotated[list, operator.add]
    research_topic: str

def agent_node(state):
    return {"messages": [llm.invoke(state["messages"])]}

def should_continue(state) -> str:
    last = state["messages"][-1]
    if hasattr(last, "tool_calls") and last.tool_calls:
        return "tools"
    return END

builder = StateGraph(ResearchState)
builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))
builder.set_entry_point("agent")
builder.add_conditional_edges("agent", should_continue)
builder.add_edge("tools", "agent")

# Add memory for multi-turn conversations
memory = MemorySaver()
graph = builder.compile(checkpointer=memory)

config = {"configurable": {"thread_id": "research-session-1"}}

# Multi-turn research
for message in [
    "Research free search APIs for AI agents",
    "Now compare the top 3 options",
    "Which would you recommend for a LangGraph project?"
]:
    result = graph.invoke({"messages": [("user", message)]}, config=config)
    print(f"Q: {message}")
    print(f"A: {result['messages'][-1].content}\n")
```

## Parallel Research with Map-Reduce

```python
from langgraph.graph import StateGraph, END
import asyncio, requests
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(model="gpt-4o")

def research_subtopic(subtopic: str) -> dict:
    """Search for a specific subtopic and summarize findings."""
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": subtopic, "num": 5}
    ).json().get("results", [])
    
    context = "\n".join(f"- {r['title']}: {r['snippet']}" for r in results)
    summary = llm.invoke(f"Summarize these search results about '{subtopic}':\n{context}")
    return {"subtopic": subtopic, "summary": summary.content}

# Map: research multiple angles
subtopics = [
    "free search APIs for AI agents 2026",
    "MCP web search servers comparison",
    "Tavily alternatives no API key"
]

findings = [research_subtopic(t) for t in subtopics]

# Reduce: synthesize
synthesis_prompt = "\n\n".join(f"**{f['subtopic']}**\n{f['summary']}" for f in findings)
final = llm.invoke(f"Synthesize these research findings into a comprehensive answer:\n{synthesis_prompt}")
print(final.content)
```

## See Also

- [LangChain Integration](langchain-integration.md)
- [CrewAI Integration](crewai-integration.md)
- [API Reference](api-reference.md)
