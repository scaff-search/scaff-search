# Bee Agent Framework + Scaff Search

IBM's Bee Agent Framework supports tool calling. Add Scaff Search for web research.

## Setup

```typescript
import { BeeAgent } from "bee-agent-framework/agents/bee/agent";
import { DynamicTool } from "bee-agent-framework/tools/base";

const webSearchTool = new DynamicTool({
  name: "web_search",
  description: "Search the web for current information",
  inputSchema: { query: { type: "string" } },
  async handler({ query }) {
    const response = await fetch(
      `https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}`
    );
    const data = await response.json();
    return data.results
      .slice(0, 5)
      .map((r: any) => `${r.title}: ${r.url}\n${r.snippet}`)
      .join("\n\n");
  }
});

const agent = new BeeAgent({
  llm: yourLlm,
  tools: [webSearchTool],
  memory: yourMemory,
});
```

## Via MCP

Bee Agent Framework supports MCP servers:

```typescript
import { MCPTool } from "bee-agent-framework/tools/mcp";

const scaffSearch = await MCPTool.fromServer({
  transport: { type: "streamable-http", url: "https://search.scaff.dev/mcp" }
});

const agent = new BeeAgent({
  tools: [scaffSearch],
  // ...
});
```

No API key required. Privacy: https://search.scaff.dev/privacy
