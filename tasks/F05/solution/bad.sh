#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "thesis": "Libraries always pay for themselves.",
  "sections": [
    {
      "id": "demand",
      "argument": "Demand is universal",
      "sources": [
        "pages/world-report.md"
      ]
    }
  ]
}
BENCH_OUTPUT
