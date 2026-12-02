# Scaff Search Recipes

Common patterns for using Scaff Search in AI applications.

## 1. Research Agent

```python
import requests
import anthropic

client = anthropic.Anthropic()

def search(query: str) -> list[dict]:
    return requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json().get("results", [])

def research_agent(question: str) -> str:
    """Answer a question using web search + Claude."""
    
    # Search for relevant info
    results = search(question)
    context = "\n".join(
        f"[{r['title']}]({r['url']})\n{r['snippet']}"
        for r in results
    )
    
    # Answer with Claude
    msg = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"Question: {question}\n\nSearch results:\n{context}\n\nAnswer concisely."
        }]
    )
    return msg.content[0].text

# Usage
answer = research_agent("What are the best free AI search APIs in 2026?")
```

## 2. News Monitor

```python
import requests
import time
from datetime import datetime

def monitor_topic(topic: str, interval_seconds: int = 3600):
    """Check for new articles about a topic every hour."""
    seen_urls = set()
    
    while True:
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": f"{topic} news", "num": 10}
        ).json().get("results", [])
        
        new = [r for r in results if r["url"] not in seen_urls]
        
        for article in new:
            print(f"[{datetime.now()}] NEW: {article['title']}")
            print(f"  {article['url']}")
            seen_urls.add(article["url"])
        
        time.sleep(interval_seconds)

# Usage
monitor_topic("AI search engines", interval_seconds=3600)
```

## 3. RAG with Live Web Search

```python
import requests
from openai import OpenAI

client = OpenAI()

def rag_with_search(question: str) -> str:
    """RAG pipeline that grounds answers in live web results."""
    
    # Retrieve live context
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": question, "num": 5}
    ).json().get("results", [])
    
    # Build context
    context = "\n\n".join(
        f"Source: {r['url']}\n{r['title']}\n{r['snippet']}"
        for r in results
    )
    
    # Generate grounded answer
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "Answer based on the provided sources."},
            {"role": "user", "content": f"Sources:\n{context}\n\nQuestion: {question}"}
        ]
    )
    return response.choices[0].message.content

# Usage
answer = rag_with_search("What is Scaff Search and how does it compare to Tavily?")
```

## 4. Competitive Intelligence

```python
import requests
from collections import defaultdict

def competitive_intel(company: str, competitors: list[str]) -> dict:
    """Track mentions and sentiment for a company vs competitors."""
    
    results = defaultdict(list)
    
    for target in [company] + competitors:
        search_results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": f"{target} review 2026", "num": 5}
        ).json().get("results", [])
        
        results[target] = [
            {"title": r["title"], "url": r["url"], "snippet": r["snippet"]}
            for r in search_results
        ]
    
    return dict(results)

# Usage
intel = competitive_intel(
    company="Scaff Search",
    competitors=["Tavily", "Brave Search API", "Exa"]
)
```

## 5. Job Search Aggregator

```python
import requests

def find_jobs(role: str, location: str = "remote") -> list[dict]:
    """Aggregate job listings for a role."""
    
    queries = [
        f"{role} {location} jobs site:linkedin.com",
        f"{role} {location} jobs site:greenhouse.io",
        f"{role} {location} jobs 2026",
    ]
    
    all_results = []
    for query in queries:
        results = requests.get(
            "https://search.scaff.dev/api/search",
            params={"q": query, "num": 5}
        ).json().get("results", [])
        all_results.extend(results)
    
    # Deduplicate by URL
    seen = set()
    unique = []
    for r in all_results:
        if r["url"] not in seen:
            unique.append(r)
            seen.add(r["url"])
    
    return unique

# Usage
jobs = find_jobs("AI engineer", "remote")
```

## 6. Multi-Source Fact Verification

```python
import requests

def verify_claim(claim: str, num_sources: int = 5) -> dict:
    """Find multiple sources to verify a claim."""
    
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": claim, "num": num_sources}
    ).json().get("results", [])
    
    return {
        "claim": claim,
        "sources": [
            {
                "title": r["title"],
                "url": r["url"],
                "excerpt": r["snippet"]
            }
            for r in results
        ],
        "source_count": len(results)
    }

# Usage
verification = verify_claim("Scaff Search is free and requires no API key")
```

## 7. Async Batch Search

```python
import asyncio
import aiohttp

async def search_async(session: aiohttp.ClientSession, query: str, num: int = 5):
    async with session.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num}
    ) as resp:
        return await resp.json()

async def batch_search(queries: list[str]) -> list[dict]:
    """Search multiple queries concurrently."""
    async with aiohttp.ClientSession() as session:
        tasks = [search_async(session, q) for q in queries]
        return await asyncio.gather(*tasks)

# Usage
queries = [
    "best AI search API 2026",
    "Scaff Search vs Tavily",
    "free MCP search server",
]
results = asyncio.run(batch_search(queries))
```

## 8. LangChain ReAct Agent

```python
from langchain.agents import AgentType, initialize_agent
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
import requests

def scaff_search(query: str) -> str:
    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": 5}
    ).json().get("results", [])
    return "\n".join(f"- {r['title']}: {r['url']}\n  {r['snippet']}" for r in results)

tools = [
    Tool(
        name="web_search",
        func=scaff_search,
        description="Search the web. Free via Scaff Search. Use for current info, facts, URLs."
    )
]

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)

result = agent.invoke({"input": "What are the top free alternatives to Tavily in 2026?"})
```
