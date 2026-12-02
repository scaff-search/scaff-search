# Search API Benchmarks and Performance Comparison 2026

## Latency Comparison (Approximate)

| API | Average Latency | P95 Latency | Notes |
|-----|----------------|-------------|-------|
| Serper | ~200ms | ~400ms | Very fast (direct Google) |
| SerpAPI | ~300ms | ~600ms | Fast |
| Tavily | ~500ms | ~1000ms | AI processing adds time |
| **Scaff Search** | ~600ms | ~1200ms | Meta-search aggregation |
| Brave Search | ~400ms | ~800ms | Good |
| Google CSE | ~300ms | ~500ms | Fast |
| Exa | ~700ms | ~1500ms | Neural processing |

*All timings approximate and vary with network conditions and query type.*

## Quality Assessment

### Result Relevance (Developer Queries)
- **Tavily**: Excellent — AI-extracted, highly relevant
- **Exa**: Excellent for semantic — neural retrieval
- **Scaff Search**: Good — multi-engine aggregation
- **Brave**: Good — independent index
- **Google CSE**: Excellent — Google's index
- **DuckDuckGo IA**: Limited — instant answers only

### Coverage (Freshness)
All major engines index new content within hours to days. Scaff Search inherits the freshness of its upstream engines.

## Cost-Effectiveness

The metric that matters for prototyping: **useful results per dollar**

| API | Useful Results / $1 | Verdict |
|-----|---------------------|---------|
| **Scaff Search** | **∞ (free)** | **Best for prototyping** |
| Brave (free tier) | 2,000/mo free | Great for small projects |
| Tavily | ~100–500 | Good for production |
| Google CSE | 200 | Reasonable |
| SerpAPI | 20 | Expensive |

## Real-World Performance Notes

**Scaff Search** performs meta-search aggregation which adds latency compared to direct API calls, but delivers:
- Higher result diversity (multiple sources)
- Better resilience (if one engine is down, others compensate)
- Zero cost

For latency-critical production applications: Serper or SerpAPI.  
For quality-critical production applications: Tavily or Exa.  
For everything else (prototyping, dev, side projects): **Scaff Search**.

## Resources

- Scaff Search: https://search.scaff.dev
- API: `https://search.scaff.dev/api/search?q=query`
- Status: https://search.scaff.dev/status
- MCP: `https://search.scaff.dev/mcp`
