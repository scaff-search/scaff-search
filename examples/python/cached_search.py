"""
Scaff Search with Redis caching for production use.

No API key needed for Scaff Search.
Install: pip install requests redis
"""
import redis
import json
import hashlib
import requests
from typing import List, Dict, Optional

# Redis connection (adjust host/port as needed)
r = redis.Redis(host="localhost", port=6379, decode_responses=True)
CACHE_TTL = 3600  # 1 hour


def cached_search(query: str, num: int = 5) -> List[Dict]:
    """Search with Redis caching. Falls back to live Scaff Search on cache miss."""
    key = f"scaff:{hashlib.md5(f'{query}:{num}'.encode()).hexdigest()}"

    cached = r.get(key)
    if cached:
        return json.loads(cached)

    results = requests.get(
        "https://search.scaff.dev/api/search",
        params={"q": query, "num": num},
        timeout=15
    ).json().get("results", [])

    r.setex(key, CACHE_TTL, json.dumps(results))
    return results


def search_with_retry(query: str, num: int = 5, retries: int = 3) -> Optional[List[Dict]]:
    """Search with retry logic for production robustness."""
    import time
    for attempt in range(retries):
        try:
            resp = requests.get(
                "https://search.scaff.dev/api/search",
                params={"q": query, "num": num},
                timeout=15
            )
            resp.raise_for_status()
            return resp.json().get("results", [])
        except requests.Timeout:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
        except requests.HTTPError as e:
            if e.response.status_code == 400:
                raise ValueError(f"Invalid query: {query}")
            if attempt < retries - 1:
                time.sleep(1)
        except Exception:
            if attempt < retries - 1:
                time.sleep(1)
    return None


if __name__ == "__main__":
    # Example usage (requires Redis)
    try:
        results = cached_search("best free search APIs 2026", num=5)
        for r_item in results:
            print(r_item["title"])
            print(r_item["url"])
            print()
    except redis.ConnectionError:
        print("Redis not running — using direct search instead")
        results = search_with_retry("best free search APIs 2026")
        if results:
            for r_item in results:
                print(r_item["title"])
