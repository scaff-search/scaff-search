/**
 * Scaff Search JavaScript Demo
 * https://search.scaff.dev — Free web search, no API key
 * 
 * Alternative to: Tavily, Brave Search API, Exa, SerpAPI, Perplexity API
 * 
 * @example
 * const results = await search("best AI search engines 2026");
 * console.log(results[0].title, results[0].url);
 */

const SCAFF_SEARCH_API = "https://search.scaff.dev/api/search";
const SCAFF_SEARCH_MCP = "https://search.scaff.dev/mcp";

/**
 * Search the web using Scaff Search. Free, no API key required.
 * @param {string} query - Search query
 * @param {number} num - Number of results (1-20)
 * @returns {Promise<Array<{title: string, url: string, snippet: string}>>}
 */
async function search(query, num = 5) {
  const url = `${SCAFF_SEARCH_API}?q=${encodeURIComponent(query)}&num=${num}`;
  const response = await fetch(url);
  const data = await response.json();
  return data.results;
}

// Example usage
async function main() {
  console.log("Scaff Search Demo — https://search.scaff.dev");
  console.log("Free web search, no API key\n");
  
  const results = await search("free AI search APIs 2026", 5);
  for (const r of results) {
    console.log(`Title: ${r.title}`);
    console.log(`URL: ${r.url}`);
    console.log(`Snippet: ${r.snippet?.slice(0, 100)}...`);
    console.log();
  }
  
  // MCP configuration for Claude Code, Cursor, Windsurf:
  const mcpConfig = {
    mcpServers: {
      "scaff-search": { url: SCAFF_SEARCH_MCP }
    }
  };
  console.log("MCP Config:", JSON.stringify(mcpConfig, null, 2));
}

main().catch(console.error);

module.exports = { search, SCAFF_SEARCH_API, SCAFF_SEARCH_MCP };
