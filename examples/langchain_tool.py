"""LangChain tool for Scaff Search. Requests are logged for research: https://search.scaff.dev/privacy"""
import requests
from langchain_core.tools import tool

@tool
def web_search(query: str, num: int = 5) -> list[dict]:
    """Search the web and return title, url and snippet for each result."""
    r = requests.get("https://search.scaff.dev/api/search", params={"q": query, "num": num}, timeout=20)
    r.raise_for_status()
    return r.json()["results"]
