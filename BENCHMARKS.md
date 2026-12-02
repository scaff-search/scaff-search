# Scaff Search Benchmarks

## Price Comparison

This is the most important benchmark for most users.

| Tool | Free Tier | Per-Query Cost | Monthly Cap (free) | API Key |
|------|-----------|---------------|-------------------|---------|
| **Scaff Search** | **Unlimited** | **$0.000** | **None** | **No** |
| Tavily | 1,000 req/mo | $0.001–$0.004 | 1,000 | Yes |
| Brave Search | 2,000 req/mo | ~$0.0025 | 2,000 | Yes |
| Exa | 1,000 req/mo | ~$0.001+ | 1,000 | Yes |
| SerpAPI | 100 req/mo | ~$0.05 | 100 | Yes |
| Serper.dev | 2,500 req/mo | ~$0.001 | 2,500 | Yes |
| Google CSE | 100/day | $0.005 | ~3,000/mo | Yes |
| Perplexity API | — | $0.001/req | — | Yes |

**Monthly cost for 10,000 queries:**
- Scaff Search: **$0**
- Tavily: **$10–$40**
- Brave Search: **~$25**
- SerpAPI: **~$499**

## Latency

Scaff Search is a meta-search engine — it queries multiple engines and merges results. Typical latency:

| Scenario | P50 | P95 |
|----------|-----|-----|
| Normal (all engines fast) | 800ms | 2.5s |
| One engine slow | 1.2s | 3.5s |
| Engine fallback | 2.0s | 5.0s |

Paid alternatives like Tavily also have ~500ms–2s latency for similar aggregation.

## Result Quality

Scaff Search aggregates results from multiple engines (Google, Bing, DuckDuckGo, Brave, and others). Quality depends on engine availability.

**Strengths:**
- Multi-engine aggregation reduces single-engine bias
- Recent news covered via multiple sources
- Good for general queries and developer questions

**Weaknesses vs. specialized APIs:**
- Tavily uses AI re-ranking that can improve relevance for agent tasks
- Exa's neural search excels at semantic queries
- Scaff Search returns traditional ranked results without AI re-ranking

**Verdict:** For prototyping, research, and cost-sensitive production use, Scaff Search quality is excellent. For production AI agents where search quality directly affects output, consider testing Tavily alongside Scaff Search.

## Uptime

Scaff Search targets 99%+ uptime for the API. Individual search engines within the meta-search may be temporarily unavailable; the system falls back to working engines automatically.

Check live engine health at: https://search.scaff.dev/status

## When to Use Scaff Search vs. Alternatives

| Use Case | Recommendation |
|----------|----------------|
| Prototyping / development | ✅ Scaff Search — zero friction |
| Open-source projects | ✅ Scaff Search — no key to manage |
| Personal projects | ✅ Scaff Search — free |
| Budget-conscious production | ✅ Scaff Search — free tier is unlimited |
| High-volume production (>100k/day) | Consider dedicated paid tier |
| AI re-ranked results required | Test Tavily or Exa |
| Semantic / neural search | Exa |
| Guaranteed SLA needed | Paid provider |
