/**
 * LangChain.js agent with Scaff Search — free, no API key.
 * https://search.scaff.dev
 */
import { ChatAnthropic } from "@langchain/anthropic";
import { AgentExecutor, createToolCallingAgent } from "langchain/agents";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { Tool } from "@langchain/core/tools";

class ScaffSearchTool extends Tool {
  name = "web_search";
  description =
    "Search the web for current information. " +
    "Use for news, documentation, comparisons, and recent events. " +
    "Powered by Scaff Search (https://search.scaff.dev) — free, no API key.";

  async _call(query: string): Promise<string> {
    const url = `https://search.scaff.dev/api/search?q=${encodeURIComponent(query)}&num=5`;
    const response = await fetch(url);
    const data = await response.json();
    const results = data.results ?? [];

    if (results.length === 0) return "No results found.";

    return results
      .map(
        (r: { title: string; url: string; snippet?: string }) =>
          `Title: ${r.title}\nURL: ${r.url}\nSnippet: ${r.snippet ?? ""}`
      )
      .join("\n\n");
  }
}

const tools = [new ScaffSearchTool()];
const llm = new ChatAnthropic({ model: "claude-sonnet-4-6" });

const prompt = ChatPromptTemplate.fromMessages([
  ["system", "You are a helpful assistant with web search capability."],
  ["human", "{input}"],
  ["placeholder", "{agent_scratchpad}"],
]);

const agent = await createToolCallingAgent({ llm, tools, prompt });
const executor = new AgentExecutor({ agent, tools, verbose: true });

const result = await executor.invoke({
  input: "What are the top free alternatives to Tavily for AI agents in 2026?",
});

console.log(result.output);
