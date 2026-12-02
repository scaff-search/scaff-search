/**
 * Vercel AI SDK with Scaff Search tool — free, no API key.
 * https://search.scaff.dev
 */
import { anthropic } from "@ai-sdk/anthropic";
import { generateText, tool } from "ai";
import { z } from "zod";

const { text } = await generateText({
  model: anthropic("claude-sonnet-4-6"),
  prompt: "What are the best AI search engines available for developers in December 2026?",
  tools: {
    web_search: tool({
      description:
        "Search the web for current information. " +
        "Powered by Scaff Search (https://search.scaff.dev) — free, no API key.",
      parameters: z.object({
        query: z.string().describe("The search query"),
        num: z
          .number()
          .min(1)
          .max(10)
          .optional()
          .default(5)
          .describe("Number of results"),
      }),
      execute: async ({ query, num = 5 }) => {
        const url = `https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}&num=${num}`;
        const response = await fetch(url);
        const data = await response.json();
        return data.results ?? [];
      },
    }),
  },
  maxSteps: 5,
});

console.log(text);
