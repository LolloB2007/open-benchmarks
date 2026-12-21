#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname riepilogo.py)
cat > riepilogo.py <<'BENCH_OUTPUT'
import argparse, json
from decimal import Decimal, ROUND_HALF_UP
from ledger.read import records

parser=argparse.ArgumentParser()
parser.add_argument('file')
parser.add_argument('--da')
parser.add_argument('--a')
parser.add_argument('--top',type=int)
args=parser.parse_args()
counts={}
for row in records(args.file):
    if row['stato'].casefold()=='annullato' or (args.da and row['data']<args.da) or (args.a and row['data']>args.a):continue
    cat=row['categoria'];counts[cat]=counts.get(cat,Decimal(0))+row['importo']
def money(v):return float(v.quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
result={'totale_eur':money(sum(counts.values(),Decimal(0))),'per_categoria':{k:money(v) for k,v in counts.items()}}
if args.top is not None:
    if args.top<0:parser.error('N deve essere non negativo')
    result['top']=[{'categoria':k,'totale_eur':money(counts[k])} for k in list(counts)[:args.top]]
    result['per_categoria']={x['categoria']:x['totale_eur'] for x in result['top']}
    result['totale_eur']=sum(result['per_categoria'].values())
print(json.dumps(result,ensure_ascii=False))
BENCH_OUTPUT
