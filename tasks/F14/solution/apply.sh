#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "D": {
    "opco_tax": 264000.0,
    "opco_dividend": 936000.0,
    "inbound_withholding": 0,
    "holdco_tax": 0,
    "admin_fee": 0,
    "parent_gross_dividend": 936000.0,
    "parent_withholding": 112320.0,
    "parent_residence_tax": 28080.0,
    "total_tax": 404400.0,
    "parent_cash": 795600.0
  },
  "H": {
    "opco_tax": 264000.0,
    "opco_dividend": 936000.0,
    "inbound_withholding": 28080.0,
    "holdco_tax": 16847.999999999996,
    "admin_fee": 18000,
    "parent_gross_dividend": 873072.0,
    "parent_withholding": 34922.88,
    "parent_residence_tax": 96037.91999999998,
    "total_tax": 439888.8,
    "parent_cash": 742111.2
  },
  "cash_difference_H_minus_D": -53488.80000000005,
  "note": "Direct ownership leaves more cash in this case; HoldCo incurs an uncreditable inbound withholding, partial HoldCo tax and a cash admin fee."
}
BENCH_OUTPUT
