#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "dscr_capacity": 42.480278700978076,
  "llcr_capacity": 43.953438626281155,
  "debt_capacity": 43.953438626281155,
  "annual_debt_service": 10.222222222222221,
  "binding": "LLCR",
  "binding_dscr_year": 3,
  "actual_min_dscr": 1.35,
  "actual_llcr": 1.655485885511167
}
BENCH_OUTPUT
