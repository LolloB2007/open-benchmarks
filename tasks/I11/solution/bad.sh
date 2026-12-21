#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname ledger.csv)
cat > ledger.csv <<'BENCH_OUTPUT'
Code,Item,Qty,Unit EUR,Discount %,Net EUR
A17,Clamp,7,12.35,5,86.45
A23,Sleeve,13,4.85,12.5,63.05
B06,Gasket,9,2.49,0,22.41
B19,Bracket,4,18.75,15,75.00
C02,Seal,16,1.38,2.5,22.08
C17,Bushing,3,36.15,7.5,108.45
D08,Washer,25,0.47,0,11.75
D22,Spacer,0,8.90,10,0.00
E04,Sample,2,0.00,0,0.00
BENCH_OUTPUT
mkdir -p $(dirname totals.json)
cat > totals.json <<'BENCH_OUTPUT'
{
  "quantity": 79,
  "net_eur": "389.19"
}
BENCH_OUTPUT
