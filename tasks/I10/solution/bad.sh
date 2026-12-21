#!/usr/bin/env bash
set -euo pipefail
cat > answer.json <<'BENCH_OUTPUT'
{
  "q1": {
    "answer": "3–30 August",
    "pages": [
      4
    ]
  },
  "q2": {
    "answer": 148,
    "pages": [
      9
    ]
  },
  "q3": {
    "answer": 93,
    "pages": [
      16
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
    "answer": 7900,
    "pages": [
      19
    ]
  },
  "q6": {
    "answer": 942,
    "pages": [
      22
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
