#!/usr/bin/env bash
# Show Backboard memory-search scores for a saved payload (use to pick the 'known' threshold).
# Usage: BACKBOARD_API_KEY=... BACKBOARD_ASSISTANT_ID=... scripts/search_backboard.sh <bug>
set -euo pipefail
QUERY=$(jq -r .log_tail "payloads/${1:?bug}.json" | grep -E '^E |Error|error' | head -12)
jq -n --arg q "$QUERY" '{query:$q, limit:3}' |
curl -sS --fail-with-body -X POST \
  "https://app.backboard.io/api/assistants/${BACKBOARD_ASSISTANT_ID:?}/memories/search" \
  -H "X-API-Key: ${BACKBOARD_API_KEY:?}" -H "Content-Type: application/json" --data @-
echo
