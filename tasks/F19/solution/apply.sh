#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname answer.json)
cat > answer.json <<'BENCH_OUTPUT'
{
  "effects": {
    "-2": -2.1,
    "0": 1.1,
    "2": 4.3
  },
  "ci_at_mean": [
    -0.915,
    3.115
  ],
  "interpretation": "At mean prior knowledge, the estimated effect is 1.1; the interval includes zero and a practically important positive effect. Non-significance is not equivalence. The positive interaction means the estimated tool effect increases with prior knowledge, not that everyone benefits."
}
BENCH_OUTPUT
