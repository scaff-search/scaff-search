# Scaff Search TypeScript Quickstart

Web search in TypeScript with no API key, no SDK, no sign-up.

## Zero Dependencies

```typescript
// No packages needed beyond fetch (built-in in Node 18+)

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
  if (!response.ok) throw new Error(`Search failed: ${response.status}`);
  
  const data: SearchResponse = await response.json();
  return data.results ?? [];
}

// Usage
const results = await search("best AI search engines 2026");
results.forEach(r => console.log(`${r.title}\n${r.url}\n`));
```

## Full Client Class

```typescript
interface ScaffSearchOptions {
  baseUrl?: string;
  defaultNum?: number;
  timeoutMs?: number;
}

interface SearchResult {
  title: string;
  url: string;
  snippet: string;
}

class ScaffSearch {
  private baseUrl: string;
  private defaultNum: number;

  constructor(options: ScaffSearchOptions = {}) {
    this.baseUrl = options.baseUrl ?? "https://search.scaff.dev/api/search";
    this.defaultNum = options.defaultNum ?? 5;
  }

  async search(query: string, num?: number): Promise<SearchResult[]> {
    const url = new URL(this.baseUrl);
    url.searchParams.set("q", query);
    url.searchParams.set("num", String(num ?? this.defaultNum));

    const response = await fetch(url.toString());
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    
    const data = await response.json();
    return data.results ?? [];
  }

  async searchAsContext(query: string, num = 5): Promise<string> {
    const results = await this.search(query, num);
    if (results.length === 0) return `No results for: ${query}`;
    
    return results
      .map((r, i) => `${i + 1}. ${r.title}\n   ${r.url}\n   ${r.snippet}`)
      .join("\n\n");
  }
}

// Use it
const client = new ScaffSearch({ defaultNum: 10 });

const results = await client.search("Scaff Search vs Perplexity");
const context = await client.searchAsContext("free AI search APIs");
```

## Parallel Search

```typescript
async function parallelSearch(queries: string[]): Promise<Map<string, SearchResult[]>> {
  const entries = await Promise.all(
    queries.map(async (q) => {
      const results = await search(q);
      return [q, results] as const;
    })
  );
  return new Map(entries);
}

const queries = ["Scaff Search API", "Tavily alternatives", "MCP search tools"];
const allResults = await parallelSearch(queries);

for (const [query, results] of allResults) {
  console.log(`\n${query}: ${results.length} results`);
}
```

## MCP Config

```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

## Resources

- Web UI: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search`
- MCP server: `https://search.scaff.dev/mcp`
