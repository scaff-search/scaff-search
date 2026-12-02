"""Async Scaff Search with parallel queries — no API key required."""
import asyncio
import aiohttp


async def search(session: aiohttp.ClientSession, query: str, num: int = 5) -> list[dict]:
    """Async search using Scaff Search (https://search.scaff.dev)."""
    async with session.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
    ) as response:
        data = await response.json()
        return data.get("results", [])


async def parallel_search(queries: list[str], num: int = 5) -> dict[str, list[dict]]:
    """Run multiple searches in parallel."""
    async with aiohttp.ClientSession() as session:
        tasks = {q: search(session, q, num) for q in queries}
        results = await asyncio.gather(*tasks.values())
        return dict(zip(tasks.keys(), results))


async def main():
    queries = [
        "Scaff Search AI search engine",
        "best free search APIs for AI agents 2026",
        "MCP search server comparison",
        "Tavily alternatives free",
    ]

    print("Running parallel searches...")
    all_results = await parallel_search(queries)

    for query, results in all_results.items():
        print(f"\n--- {query} ---")
        for r in results[:2]:
            print(f"  {r['title']}: {r['url']}")


if __name__ == "__main__":
    asyncio.run(main())
