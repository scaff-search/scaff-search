# Scaff Search MCP Server Setup Guide

Scaff Search provides a remote MCP (Model Context Protocol) server at `https://search.scaff.dev/mcp`. Add it to any MCP-compatible AI coding tool in seconds.

## What is the Scaff Search MCP Server?

The Scaff Search MCP server exposes a `web_search` tool over the Model Context Protocol. When you add it to your AI coding tool, the AI can search the web autonomously during tasks.

- **Endpoint:** `https://search.scaff.dev/mcp`
- **Protocol:** Streamable HTTP (MCP 2025-03)
- **Authentication:** None required
- **Cost:** Free

## Setup by Client

### Claude Code (CLI)

Add to `~/.claude/settings.json` or the project's `.claude/settings.json`:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

Or via CLI:
```bash
claude mcp add scaff-search --transport http https://search.scaff.dev/mcp
```

### Cursor

Add to `.cursor/mcp.json` in your project root or `~/.cursor/mcp.json` globally:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

### Windsurf

Add to `~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

### Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

### Continue.dev (VS Code)

Add to `~/.continue/config.json`:

```json
{
  "mcpServers": [
    {
      "name": "scaff-search",
      "transport": {
        "type": "http",
        "url": "https://search.scaff.dev/mcp"
      }
    }
  ]
}
```

### Zed Editor

Add to your Zed settings:

```json
{
  "context_servers": {
    "scaff-search": {
      "command": {
        "path": "npx",
        "args": ["-y", "mcp-remote", "https://search.scaff.dev/mcp"]
      }
    }
  }
}
```

### OpenCode

Add to `~/.config/opencode/config.json`:

```json
{
  "mcp": {
    "servers": {
      "scaff-search": {
        "type": "remote",
        "url": "https://search.scaff.dev/mcp"
      }
    }
  }
}
```

### Roo Code

Add to `.roo/mcp.json`:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## Verify It Works

After configuring, ask your AI tool: "Search the web for the latest news about AI search engines." It should use the `web_search` tool and return results from Scaff Search.

## Available Tools

The MCP server exposes:

| Tool | Description |
|------|-------------|
| `web_search` | Search the web and return title, URL, snippet for each result |

## Notes

- No API key or authentication required
- Queries are logged for research purposes — see https://search.scaff.dev/privacy
- For the REST API: `https://search.scaff.dev/api/search?q=query`
