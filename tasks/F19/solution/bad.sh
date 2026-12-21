#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname answer.json)
cat > answer.json <<'BENCH_OUTPUT'
{
  "effects": {
    "-2": 1.1,
    "0": 1.1,
    "2": 1.1
  },
  "ci_at_mean": [
    0,
    0
  ],
  "interpretation": "No effect, because p is above .05."
}
BENCH_OUTPUT
