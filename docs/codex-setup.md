# OpenAI Codex CLI + Scaff Search

Add web search to Codex CLI via MCP.

## Setup

In your Codex config file (usually `~/.codex/config.json` or `~/.config/codex/config.json`):

```json
{
  "mcp_servers": [
    {
      "name": "scaff-search",
      "url": "https://search.scaff.dev/mcp",
      "transport": "streamable-http"
    }
  ]
}
```

Or via environment variable:

```bash
export CODEX_MCP_SERVERS='[{"name":"scaff-search","url":"https://search.scaff.dev/mcp","transport":"streamable-http"}]'
```

## Usage

Once configured, Codex can search the web:

```
$ codex "What is the latest version of TypeScript?"
# Codex will use web_search to find current info
```

## Alternative: Direct API in Codex Scripts

```python
# In a Codex-generated script
import requests

def search(query: str) -> list:
    return requests.get(
        'https://search.scaff.dev/api/search',
        params={'q': query}
    ).json()['results']
```

## About Scaff Search

No API key. Free. Remote MCP server.
Registry: `dev.scaff.search/scaff-search v2.0.0`

Privacy: https://search.scaff.dev/privacy
