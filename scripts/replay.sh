#!/usr/bin/env bash
# Replay a saved failure payload to CI Recall (demo fallback if CI is slow).
# Usage: CI_RECALL_URL=... CI_RECALL_SECRET=... scripts/replay.sh <bug>
set -euo pipefail
curl -sS --fail-with-body -X POST "${CI_RECALL_URL:?}" \
  -H "Content-Type: application/json" \
  -H "X-Ingest-Secret: ${CI_RECALL_SECRET:?}" \
  --data @"payloads/${1:?bug name required}.json"
echo
