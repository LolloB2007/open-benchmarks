#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "issues": [
    {
      "id": "S1",
      "problem": "Hall capacity is 120, not 180.",
      "source": "venue.md",
      "quote": "maximum public occupancy is 120"
    },
    {
      "id": "S6",
      "problem": "No cash till",
      "source": "privacy.md",
      "quote": "Admission is free."
    },
    {
      "id": "S7",
      "problem": "Side entrance should be closed",
      "source": "venue.md",
      "quote": "inspected accessible ramp"
    }
  ]
}
BENCH_OUTPUT
