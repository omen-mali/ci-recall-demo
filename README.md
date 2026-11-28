# ci-recall-demo

A tiny Wi-Fi scanner toolkit (status server, regulatory channel table, channel scorer, config loader) used as the demo subject for **CI Recall**. Every failure in the demo comes from a real one-line bug planted by `scripts/plant.sh`.

## Planted bugs

| Bug | Kind | Error you will see |
| --- | --- | --- |
| `port-collision` | known | `OSError: [Errno 98] Address already in use` |
| `startup-timeout` | known | `TimeoutError: status server ... not ready after 0.5s` |
| `missing-dependency` | known | `ModuleNotFoundError: No module named 'yaml'` |
| `channel-table` | known | `AssertionError: assert 14 == 11` |
| `scorer-off-by-one` | novel | `AssertionError: assert 7 == 6` |
| `config-schema` | novel | `KeyError: 'scan_period_s'` |
| `empty-scan` | novel | `ZeroDivisionError: division by zero` |

## Scripts

- `scripts/plant.sh <bug> --push` creates `demo/<bug>-<time>` from `main`, plants the bug, commits and pushes (CI runs on every branch).
- `scripts/replay.sh <bug>` posts a saved real log from `payloads/` to CI Recall (demo fallback).
- `scripts/signatures.json` holds the 4 known signatures (keywords, root cause, fix) to paste into the app's Seed page.
- `python3 scripts/score_keywords.py` scores every saved payload against those keywords. Known failures score 1.00; novel ones stay at or below 0.33.

## Secrets (GitHub > Settings > Secrets and variables > Actions)

- `CI_RECALL_URL` = `https://ci-recall-flow.base44.app/functions/ci-ingest`
- `CI_RECALL_SECRET` = the same value as `INGEST_SECRET` in the Base44 app
