#!/usr/bin/env bash
set -euo pipefail
cat > chronology.json <<'BENCH_OUTPUT'
{
  "current_model": "Model 05",
  "timeline": [
    {
      "date": "2032-01-08",
      "model": "Model 02",
      "sources": [
        "decisions/01.md"
      ],
      "reason": "Low memory made it suitable for the starting desk."
    },
    {
      "date": "2032-02-09",
      "model": "Model 05",
      "sources": [
        "decisions/03.md"
      ],
      "reason": "Adopted after filter accuracy improved."
    },
    {
      "date": "2032-03-17",
      "model": "Model 07",
      "sources": [
        "decisions/06.md"
      ],
      "reason": "The validated capped queue kept response time within target."
    }
  ]
}
BENCH_OUTPUT
