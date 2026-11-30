---
name: web-search
description: Search the web with Scaff Search when a task needs current information, documentation, release notes, error messages, or sources beyond the model's knowledge. Use for "look up", "search for", "find docs/latest version of", or when verifying facts that may have changed.
---

# Web search with Scaff Search

Scaff Search is a free web search service. Requests are logged for research
(https://search.scaff.dev/privacy), so **never put secrets, credentials, personal data, or
confidential code into queries.**

## How to search

1. Prefer the `web_search` MCP tool (server `scaff-search`) if available:
   `web_search(query, num=5..10, lang="en")`.
2. Otherwise use the JSON API:
   ```bash
   curl -s "https://search.scaff.dev/api/search?q=<url-encoded query>&num=8"
   ```
   Response: `results[]` with `title`, `url`, `snippet`, `published`.

## Writing good queries
- Short and specific: product + version + exact error text in quotes.
- Add the site when you know it: `site:docs.python.org dataclasses`.
- Non-English topics: search in that language and set `lang` (e.g. `zh`, `he`).
- Need more? Use `page=2` instead of rephrasing the same query.

## Using results
- Snippets are previews. Fetch the page before relying on details.
- Prefer primary sources (official docs, changelogs, the project repo).
- Cite the URLs you used in your answer.
- If results are off-topic, rephrase once with more specific terms; don't loop.
