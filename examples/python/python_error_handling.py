// Python Error Handling example with Scaff Search
// Language: python
// Free web search API: https://search.scaff.dev

import requests

def search(query):
    response = requests.get(
        'https://search.scaff.dev/api/search',
        params={'q': query, 'num': 5}
    )
    return response.json()

# No API key needed. Free forever.
