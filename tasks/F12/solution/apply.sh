#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "months": [
    {
      "id": "2026-10",
      "gross_pct": 4.9,
      "net_pct": 4.5736799999999995,
      "corrected_pct": 1.5872000000000002
    },
    {
      "id": "2026-11",
      "gross_pct": 4.6,
      "net_pct": 4.1708,
      "corrected_pct": 1.01786
    }
  ],
  "assessment": "The post-close features leak future information into the morning decisions; gross returns also omit both commission and slippage. Net causal diagnostic returns are below the 4% target. The target is not substantiated, and removing contaminated trades cannot replicate a fresh causal backtest. Rebuild features as-of decision time, rerun with realistic fills and validate out-of-sample across more months.",
  "sources": [
    "strategy.md",
    "vendor.md",
    "trades.csv",
    "costs.json"
  ],
  "excluded_trades": [
    "T02",
    "T04",
    "T07",
    "T09"
  ]
}
BENCH_OUTPUT
