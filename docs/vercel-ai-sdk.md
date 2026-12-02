# Scaff Search + Vercel AI SDK

Integrate Scaff Search as a tool in the Vercel AI SDK for web search in AI applications.

## Install

```bash
npm install ai @ai-sdk/anthropic
```

## Tool Definition

```typescript
import { tool } from "ai";
import { z } from "zod";

const scaffSearchTool = tool({
  description: "Search the web for current information using Scaff Search. Free, no API key.",
  parameters: z.object({
    query: z.string().describe("The search query"),
    num: z.number().optional().default(5).describe("Number of results (1-10)"),
  }),
  execute: async ({ query, num = 5 }) => {
    const url = `https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}&num=${num}`;
    const response = await fetch(url);
    const data = await response.json();
    return data.results ?? [];
  },
});
```

## Full Next.js API Route

```typescript
// app/api/chat/route.ts
import { anthropic } from "@ai-sdk/anthropic";
import { streamText, tool } from "ai";
import { z } from "zod";

export async function POST(req: Request) {
  const { messages } = await req.json();

  const result = streamText({
    model: anthropic("claude-sonnet-4-6"),
    messages,
    tools: {
      web_search: tool({
        description: "Search the web for current information. Powered by Scaff Search — free, no API key.",
        parameters: z.object({
          query: z.string().describe("Search query"),
        }),
        execute: async ({ query }) => {
          const resp = await fetch(
            `https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}&num=5`
          );
          const data = await resp.json();
          return data.results ?? [];
        },
      }),
    },
    maxSteps: 5,
  });

  return result.toDataStreamResponse();
}
```

## Notes

- Scaff Search: https://search.scaff.dev
- API: `GET https://search.scaff.dev/api/search?q=query`
- MCP: `https://search.scaff.dev/mcp`
- Free, no API key required
