# MCP Server Setup

MCP server URL: **`https://search.scaff.dev/mcp`**

No API key or account required.

## Claude Code

```bash
claude mcp add scaff-search --transport http https://search.scaff.dev/mcp
```

Or add to `~/.claude/settings.json`:

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## Cursor

Add to `~/.cursor/mcp.json`:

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

```json
{
  "experimental": {
    "modelContextProtocolServers": [
      {
        "transport": {
          "type": "http",
          "url": "https://search.scaff.dev/mcp"
        }
      }
    ]
  }
}
```

## OpenCode / Roo Code / Cline

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp",
      "transport": "http"
    }
  }
}
```
