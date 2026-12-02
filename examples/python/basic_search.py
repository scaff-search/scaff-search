"""Basic Scaff Search example — no API key required."""
import requests


def search(query: str, num: int = 5) -> list[dict]:
    """Search the web using Scaff Search (https://search.scaff.dev)."""
    response = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=10,
    )
    response.raise_for_status()
    return response.json().get("results", [])


if __name__ == "__main__":
    results = search("best AI search engines 2026", num=5)

    for i, r in enumerate(results, 1):
        print(f"{i}. {r['title']}")
        print(f"   {r['url']}")
        print(f"   {r.get('snippet', '')[:100]}")
        print()
