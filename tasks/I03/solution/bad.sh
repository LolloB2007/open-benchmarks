#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname ledger.csv)
cat > ledger.csv <<'BENCH_OUTPUT'
Code,Depot,Units,Rate,Amount,Class
M-104,Dovek,12,2.40,28.80,A
M-108,Sarn,8,3.15,25.20,B
M-111,Orel,0,4.75,0.00,A
M-119,Velka,17,1.25,21.25,C
M-123,Neris,4,12.80,51.20,B
M-127,Leth,3,0.95,2.85,A
M-130,Hedra,-2,5.40,-10.80,R
BENCH_OUTPUT
