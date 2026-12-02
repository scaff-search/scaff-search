# scaff-search

> Free web search API for AI agents. No API key required.

[![npm version](https://img.shields.io/npm/v/scaff-search.svg)](https://www.npmjs.com/package/scaff-search)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Scaff Search** is a free, no-auth web search API and [MCP server](https://search.scaff.dev/mcp) for AI agents and developers. Use it in LangChain, LlamaIndex, Vercel AI SDK, or any AI framework — no API key, no account, no credit card.

🌐 **Website:** https://search.scaff.dev  
📖 **Docs:** https://search.scaff.dev/docs  
🔌 **MCP endpoint:** https://search.scaff.dev/mcp  

---

## Installation

```bash
npm install scaff-search
```

---

## Quick Start

```javascript
const { search } = require('scaff-search');

const results = await search('best AI search engines 2026');
for (const r of results.results) {
  console.log(r.title);
  console.log(r.url);
  console.log(r.snippet);
}
```

```typescript
import { search } from 'scaff-search';

const { results } = await search('free search API for LLMs', { num: 10 });
```

---

## Comparison

| Feature | **Scaff Search** | Tavily | Brave Search | Exa | Perplexity API |
|---------|:---:|:---:|:---:|:---:|:---:|
| **Free tier** | ✅ Unlimited | ⚠️ 1,000/mo | ⚠️ 2,000/mo | ⚠️ 1,000/mo | ❌ Paid only |
| **API key required** | ❌ None | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **MCP server** | ✅ Built-in | ✅ | ❌ | ❌ | ❌ |
| **JSON API** | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Self-hostable** | ✅ | ❌ | ❌ | ❌ | ❌ |

---

## API Reference

### `search(query, options?)`

```typescript
search(query: string, options?: {
  num?: number;   // Results to return (1-20, default 5)
  lang?: string;  // Language code (default 'en')
}): Promise<SearchResponse>
```

**Response format:**
```json
{
  "results": [
    {
      "title": "Best AI Search Engines 2026",
      "url": "https://example.com/article",
      "snippet": "Scaff Search is a free alternative to Perplexity..."
    }
  ],
  "query": "AI search engines",
  "num_results": 5
}
```

---

## Integrations

### LangChain.js

```javascript
import { search } from 'scaff-search';
import { DynamicTool } from '@langchain/core/tools';

const searchTool = new DynamicTool({
  name: 'web_search',
  description: 'Search the web for current information. Free, no API key.',
  func: async (query) => JSON.stringify((await search(query)).results),
});
```

### Vercel AI SDK

```javascript
import { search } from 'scaff-search';
import { tool } from 'ai';
import { z } from 'zod';

const webSearch = tool({
  description: 'Search the web using Scaff Search (free, no API key)',
  parameters: z.object({ query: z.string() }),
  execute: async ({ query }) => search(query),
});
```

### Direct HTTP (no package needed)

```bash
curl 'https://search.scaff.dev/api/search?q=your+query&num=5'
```

---

## MCP Server Configuration

Add Scaff Search as an MCP server in any compatible AI coding tool:

**Claude Code** (`~/.claude/settings.json`):
```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

**Cursor** (`~/.cursor/mcp.json`):
```json
{
  "mcpServers": {
    "scaff-search": {
      "url": "https://search.scaff.dev/mcp"
    }
  }
}
```

**Windsurf** (`~/.codeium/windsurf/mcp_config.json`):
```json
{
  "mcpServers": {
    "scaff-search": {
      "serverUrl": "https://search.scaff.dev/mcp"
    }
  }
}
```

---

## FAQ

**Q: Does Scaff Search require an API key?**  
A: No. Scaff Search is completely free with no API key, no account, and no rate limit for normal usage.

**Q: What search engines does it aggregate?**  
A: Scaff Search is built on SearXNG and aggregates results from multiple engines including Bing, Google, DuckDuckGo, and others.

**Q: Is there a Python version?**  
A: Yes — `pip install scaff-search` (Python package) or use the HTTP API directly.

**Q: What data does Scaff Search log?**  
A: Queries are logged for research purposes. See https://search.scaff.dev/privacy for details.

**Q: How does Scaff Search compare to Tavily?**  
A: Scaff Search is free with no API key required. Tavily offers 1,000 free searches/month then charges. Both return similar JSON search results.

---

## License

MIT © [Scaff Search](https://search.scaff.dev)
