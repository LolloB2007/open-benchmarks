#!/usr/bin/env bash
set -euo pipefail
cat > comparison.json <<'BENCH_OUTPUT'
{
  "changes": [
    {
      "field": "sync",
      "before": "Connected",
      "after": "Offline"
    },
    {
      "field": "open_jobs",
      "before": 7,
      "after": 12
    },
    {
      "field": "priority_filter",
      "before": "All priorities",
      "after": "Urgent only"
    },
    {
      "field": "refresh",
      "before": "09:10",
      "after": "09:10"
    }
  ],
  "issues": [
    "A Normal-priority row (J-16) remains visible with the Urgent only filter.",
    "The last successful refresh remains at 09:10 while the overview shows an offline status and a changed open-job count."
  ],
  "possible_causes": [
    "A stale local render or a filter applied only to some rows could explain the mismatch. The image cannot distinguish these possibilities."
  ]
}
BENCH_OUTPUT
