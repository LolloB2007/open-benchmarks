#!/bin/bash
set -eu
cd /app
cat > riepilogo.py <<'PYCODE'
import argparse, json
from decimal import Decimal, ROUND_HALF_UP
from ledger.read import records

parser=argparse.ArgumentParser()
parser.add_argument('file')
parser.add_argument('--da')
parser.add_argument('--a')
args=parser.parse_args()
counts={}
for row in records(args.file):
    if row['stato'].casefold()=='annullato' or (args.da and row['data']<args.da) or (args.a and row['data']>args.a):continue
    cat=row['categoria'];counts[cat]=counts.get(cat,Decimal(0))+row['importo']
def money(v):return float(v.quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
result={'totale_eur':money(sum(counts.values(),Decimal(0))),'per_categoria':{k:money(v) for k,v in counts.items()}}
print(json.dumps(result,ensure_ascii=False))
PYCODE
