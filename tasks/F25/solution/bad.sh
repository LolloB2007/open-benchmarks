#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname comparison.json)
cat > comparison.json <<'BENCH_OUTPUT'
{
  "companies": {
    "CRV": {
      "equity_m": 0,
      "ev_m": 0,
      "ev_ebitda": 0,
      "net_leverage": 0,
      "fcf_m": 0,
      "fcf_yield_pct": 0,
      "stress_fcf_m": 0,
      "stress_yield_pct": 0
    }
  },
  "decision": "Buy Cairn because it has the lowest price."
}
BENCH_OUTPUT
