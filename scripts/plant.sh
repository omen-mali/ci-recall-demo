#!/usr/bin/env bash
# Plant one demo bug on its own branch and commit it. Usage: scripts/plant.sh <bug> [--push]
# Known: port-collision missing-dependency startup-timeout channel-table
# Novel: scorer-off-by-one config-schema empty-scan
set -euo pipefail
bug="${1:?bug name required}"
git switch -q main
git switch -q -C "demo/$bug-$(date +%H%M%S)"
case "$bug" in
  port-collision)     sed -i.bak 's/^DEFAULT_PORT = 0 .*/DEFAULT_PORT = 50555/' scanner/server.py ;;
  startup-timeout)    sed -i.bak 's/^STARTUP_DELAY_S = 0.0 .*/STARTUP_DELAY_S = 1.0/' scanner/server.py ;;
  missing-dependency) sed -i.bak '/^pyyaml/d' requirements.txt ;;
  channel-table)      sed -i.bak 's/"CA": list(range(1, 12))/"CA": list(range(1, 15))/' scanner/regdomain.py ;;
  scorer-off-by-one)  sed -i.bak 's/(load.get(ch, 0), ch))$/(load.get(ch, 0), ch)) + 1/' scanner/scorer.py ;;
  config-schema)      sed -i.bak 's/^DEFAULTS = {"scan_period_s"/DEFAULTS = {"scan_period"/' scanner/config.py ;;
  empty-scan)         sed -i.bak '/^    if not scan:$/,/^        return None$/d' scanner/scorer.py ;;
  *) echo "unknown bug: $bug" >&2; exit 1 ;;
esac
find . -name '*.bak' -delete
git commit -qam "demo: $bug"
echo "planted $bug on $(git branch --show-current)"
if [[ "${2:-}" == "--push" ]]; then git push -q -u origin HEAD; fi
