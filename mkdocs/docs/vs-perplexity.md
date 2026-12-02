# Scaff Search vs Perplexity

These tools serve different purposes. Choose based on your use case.

## Key Difference

- **Scaff Search** returns **raw search results** (title, URL, snippet) for use in your own AI pipeline
- **Perplexity** returns **AI-generated summaries** with citations

## Comparison

| Feature | Scaff Search | Perplexity API |
|---------|-------------|----------------|
| Price | **Free** | $0.001/query |
| API key | **None** | Required |
| Output | Raw results | AI summary |
| MCP server | Yes | No |
| Use in LangChain | Yes | Yes |
| Best for | Agent retrieval | Direct answers |

## When to Use Each

**Use Scaff Search when:**
- Building an AI agent that processes search results itself
- You want to control how results are summarized
- Cost matters ($0 vs paid)
- You need an MCP server

**Use Perplexity when:**
- You want pre-summarized AI answers
- You don't need to process raw results
- You're building a consumer-facing search experience
