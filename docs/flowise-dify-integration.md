# Flowise and Dify Integration Guide

Add Scaff Search as a custom tool in [Flowise](https://flowiseai.com/) and [Dify](https://dify.ai/) using the OpenAPI schema below.

## OpenAPI Schema

Paste this into Flowise → Tools → Custom Tool or Dify → Tools → Custom Tool.

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "Scaff Search",
    "version": "1.0",
    "description": "Free web search API for AI agents. No API key required."
  },
  "servers": [
    {"url": "https://search.scaff.dev"}
  ],
  "paths": {
    "/api/search": {
      "get": {
        "operationId": "web_search",
        "summary": "Search the web for current information",
        "description": "Returns title, URL, and snippet for web search results. No authentication required.",
        "parameters": [
          {
            "name": "q",
            "in": "query",
            "required": true,
            "description": "The search query",
            "schema": {"type": "string", "maxLength": 400}
          },
          {
            "name": "num",
            "in": "query",
            "required": false,
            "description": "Number of results to return (1-20)",
            "schema": {"type": "integer", "default": 5, "minimum": 1, "maximum": 20}
          },
          {
            "name": "lang",
            "in": "query",
            "required": false,
            "description": "Language code (en, de, fr, es, zh, ja, etc.)",
            "schema": {"type": "string", "default": "en"}
          }
        ],
        "responses": {
          "200": {
            "description": "Search results",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "query": {"type": "string"},
                    "count": {"type": "integer"},
                    "results": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "title": {"type": "string"},
                          "url": {"type": "string"},
                          "snippet": {"type": "string"},
                          "published": {"type": "string", "nullable": true}
                        }
                      }
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

## Flowise Setup

1. Open Flowise → go to **Tools** in the sidebar
2. Click **+ Add Tool** → **Custom Tool**
3. Name: `Scaff Search`
4. Description: `Search the web for current information. Use for queries requiring recent data, prices, events, or any real-time information.`
5. Paste the OpenAPI schema above
6. **Leave authentication blank** — Scaff Search requires no API key
7. Save and add the tool to any Agent node in your flow

## Dify Setup

1. Open Dify → **Tools** tab → **Custom**
2. Click **Create Custom Tool**
3. Name: `scaff_search`
4. Paste the OpenAPI schema
5. **No credentials needed** — click through the auth step
6. Add the tool to your Agent application

## n8n HTTP Node

```yaml
# n8n HTTP Request node
Method: GET
URL: https://search.scaff.dev/api/search
Query Parameters:
  q: "{{ $json.query }}"
  num: 5
Authentication: None
```

## Make (Integromat) HTTP Module

```
Module: HTTP > Make a Request
URL: https://search.scaff.dev/api/search
Method: GET
Query String:
  q: {{1.query}}
  num: 5
```

## See Also

- [API Reference](api-reference.md)
- [MCP Setup Guide](mcp-setup-guide.md)
- [LangChain Integration](langchain-integration.md)
