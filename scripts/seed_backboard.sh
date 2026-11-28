#!/usr/bin/env bash
# Seed Backboard memory with the 4 known failure signatures.
# Usage: BACKBOARD_API_KEY=... BACKBOARD_ASSISTANT_ID=... scripts/seed_backboard.sh
set -euo pipefail
BASE="https://app.backboard.io/api/assistants/${BACKBOARD_ASSISTANT_ID:?}/memories"
add() {
  jq -n --arg content "$2" --arg sig "$1" --arg fix "$3" \
    '{content:$content, metadata:{signature:$sig, fix:$fix, source:"seed"}}' |
  curl -sS --fail-with-body -X POST "$BASE" \
    -H "X-API-Key: ${BACKBOARD_API_KEY:?}" -H "Content-Type: application/json" --data @-
  echo
}
add "Port collision" \
  "CI failure signature 'Port collision': OSError [Errno 98] Address already in use when two StatusServer instances bind in tests/test_server.py. Root cause: DEFAULT_PORT set to a fixed port instead of 0. Fix: bind to port 0 so the OS assigns a free port." \
  "Set DEFAULT_PORT = 0 (OS-assigned port)"
add "Service startup timeout" \
  "CI failure signature 'Service startup timeout': TimeoutError status server on port N not ready after 0.5s in wait_for_status (tests/test_server.py). Root cause: STARTUP_DELAY_S longer than the client timeout. Fix: wait on readiness or keep warm-up under the timeout." \
  "Keep STARTUP_DELAY_S below the 0.5 s client timeout"
add "Missing dependency" \
  "CI failure signature 'Missing dependency': ImportError while importing test module tests/test_config.py, ModuleNotFoundError: No module named 'yaml'. Root cause: pyyaml removed from requirements.txt. Fix: pin pyyaml in requirements.txt." \
  "Restore pyyaml==6.0.2 in requirements.txt"
add "Regulatory channel table" \
  "CI failure signature 'Regulatory channel table': AssertionError in test_canada_stops_at_channel_11, max(legal_channels('CA')) is above 11 (channels 12-14 are not legal in Canada). Root cause: CA entry in CHANNELS_24GHZ uses the wrong range. Fix: CA = range(1, 12)." \
  "Restore CA channels to range(1, 12)"
