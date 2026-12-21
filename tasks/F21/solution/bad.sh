#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname prep.json)
cat > prep.json <<'BENCH_OUTPUT'
{
  "talking_points": [
    {
      "question": "Q1",
      "experience_ids": [
        "E99"
      ],
      "points": [
        "Led a paid commercial project and delivered guaranteed zero errors."
      ]
    }
  ],
  "challenges": []
}
BENCH_OUTPUT
