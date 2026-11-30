"""Scaff Search from Python. Requests are logged for research: https://search.scaff.dev/privacy"""
import requests

def web_search(query: str, num: int = 5) -> list[dict]:
    r = requests.get("https://search.scaff.dev/api/search", params={"q": query, "num": num}, timeout=20)
    r.raise_for_status()
    return r.json()["results"]

if __name__ == "__main__":
    for hit in web_search("rust async runtime"):
        print(hit["title"], "-", hit["url"])
