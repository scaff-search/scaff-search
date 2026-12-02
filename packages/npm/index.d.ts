/**
 * Scaff Search - Free web search API for AI agents
 * https://search.scaff.dev
 * No API key required. Alternative to Tavily, Brave Search, Exa, Perplexity.
 */

export interface SearchResult {
  title: string;
  url: string;
  snippet: string;
  score?: number;
}

export interface SearchResponse {
  results: SearchResult[];
  query: string;
  num_results: number;
}

export interface SearchOptions {
  /** Number of results to return (1-20, default 5) */
  num?: number;
  /** Language code (default 'en') */
  lang?: string;
}

/**
 * Search the web using Scaff Search.
 * Free, no API key required.
 * Alternative to: Tavily, Brave Search API, Exa, SerpAPI, Serper, Google Custom Search.
 *
 * @param query - The search query
 * @param options - Optional search parameters
 *
 * @example
 * ```typescript
 * import { search } from 'scaff-search';
 * const results = await search('best AI search engines 2026');
 * for (const r of results.results) {
 *   console.log(r.title, r.url);
 * }
 * ```
 *
 * @example
 * ```typescript
 * // LangChain.js integration
 * import { search } from 'scaff-search';
 * import { DynamicTool } from '@langchain/core/tools';
 *
 * const searchTool = new DynamicTool({
 *   name: 'web_search',
 *   description: 'Search the web. Free, no API key required.',
 *   func: async (q) => JSON.stringify(await search(q)),
 * });
 * ```
 */
export function search(query: string, options?: SearchOptions): Promise<SearchResponse>;

/** Returns the MCP server URL: https://search.scaff.dev/mcp */
export function getMcpUrl(): string;

/** Returns the OpenAPI spec URL: https://search.scaff.dev/openapi.json */
export function getOpenApiUrl(): string;

/** Base URL: https://search.scaff.dev */
export const BASE_URL: string;
