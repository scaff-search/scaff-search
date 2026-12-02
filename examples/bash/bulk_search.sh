#!/usr/bin/env bash
# Bulk search with Scaff Search — run multiple queries from a file
# https://search.scaff.dev — no API key required
#
# Usage: ./bulk_search.sh queries.txt [output_dir]
# queries.txt: one query per line

set -euo pipefail

QUERIES_FILE="${1:-}"
OUTPUT_DIR="${2:-./search_results}"

if [[ -z "$QUERIES_FILE" ]] || [[ ! -f "$QUERIES_FILE" ]]; then
  echo "Usage: $0 queries.txt [output_dir]"
  echo ""
  echo "queries.txt format: one query per line"
  exit 1
fi

mkdir -p "$OUTPUT_DIR"

while IFS= read -r query || [[ -n "$query" ]]; do
  [[ -z "$query" ]] && continue
  [[ "$query" == \#* ]] && continue

  echo "Searching: $query"

  ENCODED=$(python3 -c "import urllib.parse,sys; print(urllib.parse.quote_plus(sys.argv[1]))" "$query")
  SAFE_NAME=$(echo "$query" | tr ' /' '__' | tr -cd '[:alnum:]_-' | head -c 60)
  OUTPUT_FILE="$OUTPUT_DIR/${SAFE_NAME}.json"

  curl -s "https://search.scaff.dev/api/search?q=${ENCODED}&num=10" > "$OUTPUT_FILE"
  echo "  → Saved to $OUTPUT_FILE"

  sleep 0.5  # be polite

done < "$QUERIES_FILE"

echo ""
echo "Done. Results in: $OUTPUT_DIR"
