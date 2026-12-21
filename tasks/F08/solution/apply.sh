#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "metrics": {
    "post_equity": 200,
    "subsidiary_cash": 50,
    "post_ev": 195,
    "investor_pct": 30.0,
    "parent_pct": 70.0,
    "parent_cash": 20,
    "retained_value": 140.0,
    "parent_total_value": 160.0,
    "difference_vs_market": 15.0
  },
  "explanation": "The subsidiary receives the primary cash and funds investment capacity; secondary cash goes to Copperfern. The investor gets a minority position; Copperfern retains majority control and future upside but dilutes its economic share. The comparison suggests possible value recognition relative to the analyst residual, not certain wealth creation or a guaranteed rerating. Returns depend on project utilization and capital allocation."
}
BENCH_OUTPUT
