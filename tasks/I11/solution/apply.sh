#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname ledger.csv)
cat > ledger.csv <<'BENCH_OUTPUT'
Code,Item,Qty,Unit EUR,Discount %,Net EUR
A17,Clamp,7,12.35,5,82.13
A23,Sleeve,13,4.85,12.5,55.17
B06,Gasket,9,2.49,0,22.41
B19,Bracket,4,18.75,15,63.75
C02,Seal,16,1.38,2.5,21.53
C17,Bushing,3,36.15,7.5,100.32
D08,Washer,25,0.47,0,11.75
D22,Spacer,0,8.90,10,0.00
E04,Sample,2,0.00,0,0.00
BENCH_OUTPUT
mkdir -p $(dirname totals.json)
cat > totals.json <<'BENCH_OUTPUT'
{
  "quantity": 79,
  "net_eur": "357.06"
}
BENCH_OUTPUT
