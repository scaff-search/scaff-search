"""RAG pipeline with live web search using Scaff Search — no API key."""
import requests
from anthropic import Anthropic


def get_web_context(query: str, num: int = 5) -> str:
    """Fetch live web search results as context string."""
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
    )
    results = response.json().get("results", [])
    if not results:
        return "No web results found."

    lines = [f"Web search results for '{query}':\n"]
    for i, r in enumerate(results, 1):
        lines.append(f"{i}. {r['title']}")
        lines.append(f"   Source: {r['url']}")
        lines.append(f"   {r.get('snippet', '')}")
        lines.append("")

    return "\n".join(lines)


def rag_query(user_question: str) -> str:
    """Answer a question using live web search as context."""
    client = Anthropic()

    # Get relevant web context
    web_context = get_web_context(user_question)

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        system=(
            "You are a helpful assistant. Use the provided web search results as context "
            "to answer the user's question. Cite sources when relevant."
        ),
        messages=[
            {
                "role": "user",
                "content": f"{web_context}\n\nQuestion: {user_question}",
            }
        ],
    )

    return response.content[0].text


if __name__ == "__main__":
    question = "What are the main differences between Scaff Search and Perplexity?"
    answer = rag_query(question)
    print(answer)
