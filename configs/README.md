# MCP client configs

Server URL: `https://search.scaff.dev/mcp` — Streamable HTTP, no auth. Requests are logged for research (https://search.scaff.dev/privacy).

| Client | File |
|---|---|
| Claude Code | `claude mcp add --transport http scaff-search https://search.scaff.dev/mcp` |
| Cursor | [cursor.mcp.json](cursor.mcp.json) → `~/.cursor/mcp.json` or `.cursor/mcp.json` |
| VS Code (Copilot) | [vscode.mcp.json](vscode.mcp.json) → `.vscode/mcp.json` |
| Windsurf | [windsurf.mcp_config.json](windsurf.mcp_config.json) → `~/.codeium/windsurf/mcp_config.json` |
| Claude Desktop | [claude_desktop_config.json](claude_desktop_config.json) (via `mcp-remote`), or Settings → Connectors → add `https://search.scaff.dev/mcp` |
| Other | [generic.mcp.json](generic.mcp.json) |
