# Scaff Search vs Brave Search API

## Comparison

| Feature | Scaff Search | Brave Search API |
|---------|-------------|-----------------|
| Price | **Free** | Free (2k/mo) then paid |
| API key | **None** | Required |
| Free tier limit | **Unlimited** | 2,000 queries/month |
| MCP server | **Yes** | No |
| Privacy focus | Yes | Yes |
| Independence from Google | Yes | Yes |

## Key Takeaways

- Both are privacy-focused search engines that don't rely solely on Google
- Scaff Search has no rate limit and needs no API key
- Brave Search API requires account creation and has a free tier cap
- Scaff Search offers an MCP server; Brave does not

## Code Example

```python
# Scaff Search — no key, unlimited
results = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "your query"}
).json()["results"]

# Brave Search — requires API key
headers = {"Accept": "application/json", "X-Subscription-Token": "BSA_KEY"}
results = requests.get(
    "https://api.search.brave.com/res/v1/web/search",
    params={"q": "your query"},
    headers=headers
).json()["web"]["results"]
```
