/**
 * Scaff Search - Free web search API for AI agents
 * https://search.scaff.dev
 *
 * No API key required. Free to use.
 * Alternative to Tavily, Brave Search, Exa, Perplexity API, SerpAPI.
 *
 * @example
 * const { search } = require('scaff-search');
 * const results = await search('latest AI search engines 2026');
 * console.log(results);
 */

const BASE_URL = 'https://search.scaff.dev';

/**
 * Search the web using Scaff Search API.
 * Free, no API key required.
 *
 * @param {string} query - The search query
 * @param {Object} [options={}] - Options
 * @param {number} [options.num=5] - Number of results (1-20)
 * @param {string} [options.lang='en'] - Language code
 * @returns {Promise<{results: Array<{title: string, url: string, snippet: string}>}>}
 *
 * @example
 * // Basic search
 * const results = await search('AI search engines');
 *
 * // With options
 * const results = await search('MCP servers list', { num: 10 });
 */
async function search(query, options = {}) {
  const { num = 5, lang = 'en' } = options;
  const url = new URL(`${BASE_URL}/api/search`);
  url.searchParams.set('q', query);
  url.searchParams.set('num', String(num));
  if (lang !== 'en') url.searchParams.set('lang', lang);

  const response = await fetch(url.toString());
  if (!response.ok) {
    throw new Error(`Scaff Search API error: ${response.status} ${response.statusText}`);
  }
  return response.json();
}

/**
 * Get the MCP server URL for Scaff Search.
 * Use this in your MCP client configuration (Claude Code, Cursor, Windsurf, etc.).
 *
 * @returns {string} MCP server URL
 *
 * @example
 * // In your MCP config (e.g. ~/.claude/settings.json):
 * // { "mcpServers": { "scaff-search": { "url": getMcpUrl() } } }
 */
function getMcpUrl() {
  return `${BASE_URL}/mcp`;
}

/**
 * Get the OpenAPI spec URL.
 * @returns {string}
 */
function getOpenApiUrl() {
  return `${BASE_URL}/openapi.json`;
}

module.exports = { search, getMcpUrl, getOpenApiUrl, BASE_URL };
