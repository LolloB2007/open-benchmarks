#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "duplicate_lines": [
    "L10"
  ],
  "included_in": [
    "L01"
  ],
  "reported_total": 61.05,
  "overstatement": 2.4,
  "corrected_total": 58.65,
  "explanation": "Grid interface installation is already in turnkey scope W03. Remove the separate L10 roll-up, but retain the access fee, regulator testing, owner oversight, spares, reserves and fees."
}
BENCH_OUTPUT
