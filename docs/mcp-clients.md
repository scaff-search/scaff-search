# Scaff Search MCP Client Setup

The Scaff Search MCP server is at `https://search.scaff.dev/mcp`. It uses Streamable HTTP transport — no local process, no npm install, no Docker.

## Claude Code

Add to `~/.claude.json`:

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
claude mcp add scaff-search --url https://search.scaff.dev/mcp
```

Then in Claude Code, the `web_search` tool is available automatically.

## Cursor

Add to `.cursor/mcp.json` in your project root (or `~/.cursor/mcp.json` globally):

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## Windsurf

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

## Continue.dev

Add to `~/.continue/config.json`:

```json
{
  "experimental": {
    "modelContextProtocolServers": [
      {
        "transport": {
          "type": "streamable-http",
          "url": "https://search.scaff.dev/mcp"
        }
      }
    ]
  }
}
```

## Zed

Add to your Zed settings (`~/.config/zed/settings.json`):

```json
{
  "context_servers": {
    "scaff-search": {
      "source": "custom",
      "command": {
        "url": "https://search.scaff.dev/mcp"
      }
    }
  }
}
```

## OpenCode

Add to your OpenCode config:

```json
{
  "mcp": {
    "servers": {
      "scaff-search": {
        "url": "https://search.scaff.dev/mcp"
      }
    }
  }
}
```

## Cline (VS Code)

In Cline settings (`cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp",
      "disabled": false,
      "autoApprove": ["web_search"]
    }
  }
}
```

## Roo Code

Add to Roo Code MCP configuration:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS):

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## Generic MCP Client

Any MCP client supporting Streamable HTTP transport:

- Transport: `streamable-http`
- URL: `https://search.scaff.dev/mcp`
- Authentication: None required

### Available Tools

| Tool | Description | Parameters |
|------|-------------|------------|
| `web_search` | Search the web | `query` (string), `num_results` (int, optional, default 5) |

### Example Tool Call

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "web_search",
    "arguments": {
      "query": "best free AI search APIs 2026",
      "num_results": 5
    }
  }
}
```
