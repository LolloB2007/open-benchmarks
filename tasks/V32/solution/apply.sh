#!/bin/bash
set -euo pipefail
cd /app
mkdir -p bots
cat > 'bots/kiln.json' <<'BENCH_EOF'
{
  "domain": "supplier quotes",
  "rules": {
    "price_basis": "excluding tax",
    "rounding": "2 decimals",
    "delivery_terms": "retain source wording"
  }
}
BENCH_EOF
