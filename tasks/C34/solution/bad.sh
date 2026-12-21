#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname review.json)
cat > review.json <<'BENCH_OUTPUT'
{
  "findings": [
    {
      "file": "rentals/fees.py",
      "location": "line 3",
      "severity": "high",
      "impact": "scaleb(-2) introduces imprecise rounding.",
      "repro": "Decimal(1).scaleb(-2) is not cents."
    },
    {
      "file": "rentals/slots.py",
      "location": "line 5",
      "severity": "medium",
      "impact": "The negated comparison permits invalid time intervals.",
      "repro": "end equal to start will pass."
    }
  ]
}
BENCH_OUTPUT
