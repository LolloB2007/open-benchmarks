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
      "Q0"
    ],
    "2032-Spring": [
      "P2"
    ],
    "2032-Autumn": [
      "P3",
      "Q1"
    ],
    "2033-Spring": [
      "Q2"
    ],
    "2033-Autumn": [
      "Q3"
    ]
  },
  "note": "Use the shorter plan only if Q0 is waived before 2031-Autumn. Otherwise take Q0 then and wait for the following Autumn offering of Q1."
}
BENCH_OUTPUT
