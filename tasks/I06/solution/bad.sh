#!/usr/bin/env bash
set -euo pipefail
cat > comparison.json <<'BENCH_OUTPUT'
{
  "changes": [
    {
      "field": "sync",
      "before": "Offline",
      "after": "Connected"
    }
  ],
  "issues": [
    "The back end definitely lost data."
  ]
}
BENCH_OUTPUT
