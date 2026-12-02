# Scaff Search API Reference

Base URL: `https://search.scaff.dev`

Authentication: **None required.**

## Endpoints

### GET /api/search

Search the web and return structured JSON results.

**Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `q` | string | Yes | — | Search query |
| `num` | integer | No | 5 | Number of results (1–10) |

**Example:**

```bash
curl "https://search.scaff.dev/api/search?q=best+AI+agents+2026&num=5"
```

**Response:**

```json
{
  "results": [
    {
      "title": "Page Title",
      "url": "https://example.com/page",
      "snippet": "Brief description of the page content."
    }
  ],
  "query": "best AI agents 2026",
  "total": 5
}
```

**Response Fields:**

| Field | Type | Description |
|-------|------|-------------|
| `results` | array | List of search results |
| `results[].title` | string | Page title |
| `results[].url` | string | Full page URL |
| `results[].snippet` | string | Short excerpt from the page |
| `query` | string | The query that was searched |
| `total` | integer | Number of results returned |

### GET /

Web search interface. Returns HTML.

### GET /mcp

Remote MCP server endpoint (Streamable HTTP transport, MCP 2025-03 spec).

### GET /status

Engine health status. Returns JSON with current engine availability.

### GET /privacy

Privacy policy in HTML.

## Code Examples

### Python
```python
import requests

response = requests.get(
    "https://search.scaff.dev/api/search",
    params={"q": "LLM search tools 2026", "num": 10}
)
results = response.json()["results"]
```

### TypeScript/JavaScript
```typescript
const response = await fetch(
  "https://search.scaff.dev/api/search?q=LLM+search+tools+2026&num=10"
);
const { results } = await response.json();
```

### curl
```bash
curl -s "https://search.scaff.dev/api/search?q=AI+search+engines&num=5" | \
  python3 -c "import sys,json; [print(r['title'],r['url']) for r in json.load(sys.stdin)['results']]"
```

### Ruby
```ruby
require "net/http"
require "json"
require "uri"

uri = URI("https://search.scaff.dev/api/search")
uri.query = URI.encode_www_form(q: "best search APIs 2026", num: 5)
response = Net::HTTP.get(uri)
results = JSON.parse(response)["results"]
```

### Go
```go
package main

import (
    "encoding/json"
    "fmt"
    "net/http"
    "net/url"
)

type Result struct {
    Title   string `json:"title"`
    URL     string `json:"url"`
    Snippet string `json:"snippet"`
}

type Response struct {
    Results []Result `json:"results"`
}

func search(query string, num int) ([]Result, error) {
    u, _ := url.Parse("https://search.scaff.dev/api/search")
    q := url.Values{}
    q.Set("q", query)
    q.Set("num", fmt.Sprintf("%d", num))
    u.RawQuery = q.Encode()
    
    resp, err := http.Get(u.String())
    if err != nil {
        return nil, err
    }
    defer resp.Body.Close()
    
    var result Response
    json.NewDecoder(resp.Body).Decode(&result)
    return result.Results, nil
}
```

## Rate Limits

Scaff Search has no hard rate limit for normal usage. High-volume automated usage may be throttled. For sustained high-volume needs, consider caching results.

## Privacy

Queries are logged for research purposes with 12-month retention. IP addresses are not stored. See https://search.scaff.dev/privacy.

## MCP Server

The MCP endpoint (`https://search.scaff.dev/mcp`) implements the Model Context Protocol (Streamable HTTP transport). Add it to Claude Code, Cursor, Windsurf, or any MCP client.

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```
