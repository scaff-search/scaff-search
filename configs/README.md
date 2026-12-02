# MCP Client Configurations for Scaff Search

Remote MCP endpoint: `https://search.scaff.dev/mcp` — Streamable HTTP, no auth required.

| File | Client |
|------|--------|
| `claude_desktop_config.json` | Claude Desktop |
| `cursor.mcp.json` | Cursor |
| `vscode.mcp.json` | VS Code (Copilot Chat) |
| `windsurf.mcp_config.json` | Windsurf (Codeium) |
| `generic.mcp.json` | Any client using `mcpServers` key |
| `codex.json` | OpenAI Codex CLI |
| `opencode.json` | OpenCode (sst/opencode) |
| `roo-code.json` | Roo Code / Kilo Code |
| `kilo-code.json` | Kilo Code (Roo Code rebrand) |
| `continue.json` | Continue.dev |
| `zed.json` | Zed editor |
| `aider.json` | Aider (use `--mcp-server` flag) |

## Quick start

For most clients that accept `mcpServers`:
```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

For `mcp-remote` compatible clients (older Claude Desktop, etc.):
```json
{
  "mcpServers": {
    "scaff-search": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://search.scaff.dev/mcp"]
    }
  }
}
```

## Additional Configs

- `jetbrains.json` — JetBrains AI Assistant (IntelliJ, PyCharm, etc.)
- `cody.json` — Sourcegraph Cody
- `amp.json` — Amp (by Sourcegraph)
- `tabby.json` — Tabby
