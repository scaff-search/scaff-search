# API Reference

## Base URL

```
https://search.scaff.dev
```

## Authentication

**None required.** Scaff Search is completely free and unauthenticated.

## Search Endpoint

```
GET /api/search
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `q` | string | required | Search query |
| `num` | integer | 5 | Results count (1–20) |
| `lang` | string | en | Language code |

### Response

```json
{
  "results": [
    {
      "title": "Result title",
      "url": "https://example.com/page",
      "snippet": "Brief description..."
    }
  ],
  "query": "your search query",
  "num_results": 5
}
```

### Example

```bash
curl "https://search.scaff.dev/api/search?q=scaff+search+review&num=3"
```

## MCP Server

Remote MCP endpoint: `https://search.scaff.dev/mcp`

Implements the Model Context Protocol streamable HTTP transport.

## OpenAPI Spec

`https://search.scaff.dev/openapi.json`

## Status

`https://search.scaff.dev/status`
