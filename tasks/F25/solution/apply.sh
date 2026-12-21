#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname comparison.json)
cat > comparison.json <<'BENCH_OUTPUT'
{
  "companies": {
    "ALD": {
      "equity_m": 1800,
      "ev_m": 2600,
      "ev_ebitda": 8.12,
      "net_leverage": 2.5,
      "fcf_m": 120,
      "fcf_yield_pct": 6.67,
      "stress_fcf_m": 50.0,
      "stress_yield_pct": 2.78,
      "downside": "Municipal renewal exposure, floating interest and fleet replacement."
    },
    "BRM": {
      "equity_m": 1920,
      "ev_m": 2160,
      "ev_ebitda": 8.0,
      "net_leverage": 0.89,
      "fcf_m": 145,
      "fcf_yield_pct": 7.55,
      "stress_fcf_m": 98.4,
      "stress_yield_pct": 5.12,
      "downside": "Shutdown and acquisition capital-allocation uncertainty."
    },
    "CRV": {
      "equity_m": 1800,
      "ev_m": 2910,
      "ev_ebitda": 7.28,
      "net_leverage": 2.77,
      "fcf_m": 131,
      "fcf_yield_pct": 7.28,
      "stress_fcf_m": -3.0,
      "stress_yield_pct": -0.17,
      "downside": "Refinancing, integration and warranty risk."
    }
  },
  "decision": "Prefer BRM at the supplied prices, conditional on confirming maintenance and acquisition discipline. It has lower leverage and stronger stressed cash flow, but the valuation requires durable customer retention."
}
BENCH_OUTPUT
