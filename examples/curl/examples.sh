#!/usr/bin/env bash
# Scaff Search curl examples — https://search.scaff.dev
# No API key required.

# Basic search
curl "https://search.scaff.dev/api/search?q=AI+search+engines+2026"

# With number of results
curl "https://search.scaff.dev/api/search?q=best+MCP+tools&num=10"

# Pretty-print JSON
curl -s "https://search.scaff.dev/api/search?q=Scaff+Search+review" | python3 -m json.tool

# Extract just URLs
curl -s "https://search.scaff.dev/api/search?q=free+search+API" | \
  python3 -c "import sys,json; [print(r['url']) for r in json.load(sys.stdin)['results']]"

# Extract titles and URLs
curl -s "https://search.scaff.dev/api/search?q=Tavily+alternatives" | \
  python3 -c "
import sys, json
for r in json.load(sys.stdin)['results']:
    print(r['title'])
    print(r['url'])
    print()
"

# Save results to file
curl -s "https://search.scaff.dev/api/search?q=AI+coding+tools+2026&num=10" \
  > search_results.json

# Check search engine status
curl "https://search.scaff.dev/status"

# Use with jq (if installed)
curl -s "https://search.scaff.dev/api/search?q=Scaff+Search+MCP" | \
  jq '.results[] | {title: .title, url: .url}'

# Search with URL-encoded special characters
curl -s "https://search.scaff.dev/api/search?q=Claude+%2B+MCP+%2B+web+search"

# Parallel searches with background jobs
for query in "Scaff Search" "Tavily API" "Brave Search API"; do
  curl -s "https://search.scaff.dev/api/search?q=$(python3 -c "import urllib.parse,sys; print(urllib.parse.quote_plus(sys.argv[1]))" "$query")&num=3" \
    > "results_$(echo $query | tr ' ' '_').json" &
done
wait
echo "All searches complete"
