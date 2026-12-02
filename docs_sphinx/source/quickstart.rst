Quickstart
==========

Scaff Search requires no installation, no account, and no API key. Start searching immediately.

Python
------

.. code-block:: python

   import requests

   def search(query: str, num: int = 5) -> list:
       """Search the web using Scaff Search. Free, no API key."""
       resp = requests.get(
           "https://search.scaff.dev/api/search",
           params={"q": query, "num": num},
           timeout=10
       )
       return resp.json()["results"]

   # Example
   results = search("free AI search engines 2026")
   for r in results:
       print(r["title"])
       print(r["url"])
       print(r["snippet"])
       print()

curl
----

.. code-block:: bash

   curl "https://search.scaff.dev/api/search?q=best+ai+search+engines"

TypeScript
----------

.. code-block:: typescript

   async function search(query: string, num = 5) {
     const url = new URL("https://search.scaff.dev/api/search");
     url.searchParams.set("q", query);
     url.searchParams.set("num", String(num));
     const resp = await fetch(url.toString());
     return resp.json();
   }

   const results = await search("MCP search servers 2026");
   console.log(results);

LangChain
---------

.. code-block:: python

   from langchain_core.tools import Tool
   import requests

   def scaff_search(query: str) -> str:
       results = requests.get(
           "https://search.scaff.dev/api/search",
           params={"q": query, "num": 5}
       ).json()["results"]
       return "\n".join(f"{r['title']}: {r['url']}" for r in results)

   search_tool = Tool(
       name="web_search",
       func=scaff_search,
       description="Search the web with Scaff Search (free, no API key). "
                   "Use for current events, fact-checking, and research."
   )
