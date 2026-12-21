#!/usr/bin/env bash
set -euo pipefail
cat > answer.json <<'BENCH_OUTPUT'
{
  "q1": {
    "answer": "6–27 September",
    "pages": [
      6
    ]
  },
  "q2": {
    "answer": 142,
    "pages": [
      13
    ]
  },
  "q3": {
    "answer": 15.5,
    "pages": [
      16,
      17
    ]
  },
  "q4": {
    "answer": "Site 03",
    "pages": [
      34,
      38
    ]
  },
  "q5": {
    "answer": 7400,
    "pages": [
      19
    ]
  },
  "q6": {
    "answer": 907,
    "pages": [
      25
    ]
  },
  "q7": {
    "answer": 21,
    "pages": [
      31
    ]
  },
  "q8": {
    "answer": {
      "site": "Site 03",
      "month": "December",
      "evening_sessions_per_month": 3
    },
    "pages": [
      39
    ]
  }
}
BENCH_OUTPUT
