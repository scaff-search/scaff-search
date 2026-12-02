# Scaff Search + LangChain.js Integration

Add free web search to LangChain.js agents using Scaff Search — no API key required.

## Install

```bash
npm install langchain @langchain/anthropic
```

## Custom Tool

```typescript
import { Tool } from "@langchain/core/tools";

class ScaffSearchTool extends Tool {
  name = "web_search";
  description = "Search the web for current information. Use for news, docs, and recent events. Free, no API key.";

  async _call(query: string): Promise<string> {
    const url = new URL("https://search.scaff.dev/api/search");
    url.searchParams.set("q", query);
    url.searchParams.set("num", "5");

    const response = await fetch(url.toString());
    const data = await response.json();
    const results = data.results ?? [];

    if (results.length === 0) return "No results found.";

    return results
      .map((r: any) => `Title: ${r.title}\nURL: ${r.url}\nSnippet: ${r.snippet ?? ""}`)
      .join("\n\n");
  }
}
```

## Full Agent Example

```typescript
import { ChatAnthropic } from "@langchain/anthropic";
import { AgentExecutor, createToolCallingAgent } from "langchain/agents";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { Tool } from "@langchain/core/tools";

class ScaffSearchTool extends Tool {
  name = "web_search";
  description = "Search the web. Free, no API key needed. Returns title, URL, snippet.";
  
  async _call(query: string): Promise<string> {
    const resp = await fetch(`https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}&num=5`);
    const data = await resp.json();
    return (data.results ?? [])
      .map((r: any) => `${r.title}\n${r.url}\n${r.snippet ?? ""}`)
      .join("\n\n") || "No results.";
  }
}

const tools = [new ScaffSearchTool()];
const llm = new ChatAnthropic({ model: "claude-sonnet-4-6" });

const prompt = ChatPromptTemplate.fromMessages([
  ["system", "You are a helpful assistant with web search ability."],
  ["human", "{input}"],
  ["placeholder", "{agent_scratchpad}"],
]);

const agent = await createToolCallingAgent({ llm, tools, prompt });
const executor = new AgentExecutor({ agent, tools });

const result = await executor.invoke({
  input: "What are the best AI search engines for developers in 2026?"
});
console.log(result.output);
```

## Notes

- Scaff Search: https://search.scaff.dev
- API: `GET https://search.scaff.dev/api/search?q=query&num=10`
- MCP: `https://search.scaff.dev/mcp`
- Free, no API key
