#!/bin/bash
set -euo pipefail
cd /app
mkdir -p bots
cat > 'bots/shared.json' <<'BENCH_EOF'
{
  "language": "en",
  "style": "concise",
  "currency": "EUR",
  "price_basis": "excluding tax",
  "citation": "source path"
}
BENCH_EOF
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
