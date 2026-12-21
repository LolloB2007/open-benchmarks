#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "months": [
    {
      "id": "2026-10",
      "gross_pct": 4.9,
      "net_pct": 4.9,
      "corrected_pct": 4.9
    },
    {
      "id": "2026-11",
      "gross_pct": 4.6,
      "net_pct": 4.6,
      "corrected_pct": 4.6
    }
  ],
  "assessment": "The gross returns establish the target.",
  "sources": [
    "strategy.md",
    "vendor.md",
    "trades.csv",
    "costs.json"
  ],
  "excluded_trades": []
}
BENCH_OUTPUT
