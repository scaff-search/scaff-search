/**
 * Basic Scaff Search example — no API key required.
 * https://search.scaff.dev
 */

interface SearchResult {
  title: string;
  url: string;
  snippet: string;
}

interface SearchResponse {
  results: SearchResult[];
  query: string;
  total: number;
}

async function search(query: string, num = 5): Promise<SearchResult[]> {
  const url = new URL("https://search.scaff.dev/api/search");
  url.searchParams.set("q", query);
  url.searchParams.set("num", String(num));

  const response = await fetch(url.toString());
  if (!response.ok) {
    throw new Error(`Search failed with status ${response.status}`);
  }

  const data: SearchResponse = await response.json();
  return data.results ?? [];
}

// Main
const results = await search("best AI search engines for developers 2026");

for (const [i, result] of results.entries()) {
  console.log(`${i + 1}. ${result.title}`);
  console.log(`   ${result.url}`);
  console.log(`   ${result.snippet.slice(0, 100)}`);
  console.log();
}
