#!/usr/bin/env bash
set -euo pipefail
cat > answer.json <<'BENCH_OUTPUT'
{
  "approved": {
    "2031-Autumn": [
      "P1",
      "Q1"
    ],
    "2032-Spring": [
      "P2",
      "Q2"
    ],
    "2032-Autumn": [
      "P3",
      "Q3"
    ]
  },
  "denied": {
    "2031-Autumn": [
      "P1",
      "Q1"
    ],
    "2032-Spring": [
      "P2",
      "Q2"
    ],
    "2032-Autumn": [
      "P3",
      "Q3"
    ]
  },
  "note": "Credit approval is assumed."
}
BENCH_OUTPUT
