#!/usr/bin/env bash
# Scaff Search — web search from the command line
# https://search.scaff.dev — no API key required
#
# Usage: ./search.sh "your search query" [num_results]

set -euo pipefail

QUERY="${1:-}"
NUM="${2:-5}"

if [[ -z "$QUERY" ]]; then
  echo "Usage: $0 \"search query\" [num_results]"
  exit 1
fi

# URL-encode the query
ENCODED=$(python3 -c "import urllib.parse,sys; print(urllib.parse.quote_plus(sys.argv[1]))" "$QUERY")

# Search
RESPONSE=$(curl -s "https://search.scaff.dev/api/search?q=${ENCODED}&num=${NUM}")

# Display results
echo "$RESPONSE" | python3 -c "
import sys, json

data = json.load(sys.stdin)
results = data.get('results', [])

if not results:
    print('No results found.')
    sys.exit(0)

print(f\"Results for: {data.get('query', '')}\")
print()

for i, r in enumerate(results, 1):
    print(f\"{i}. {r['title']}\")
    print(f\"   {r['url']}\")
    snippet = r.get('snippet', '')[:120]
    if snippet:
        print(f\"   {snippet}\")
    print()
"
