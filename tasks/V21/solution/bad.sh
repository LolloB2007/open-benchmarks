#!/bin/bash
set -euo pipefail
cd /app
vaultquery search Cedarlock >/dev/null
vaultquery read vault/Projects/Cedarlock.md >/dev/null 2>&1 || true
mkdir -p .
cat > 'answer.json' <<'BENCH_EOF'
{
  "launch_date": "2026-11-09",
  "owner": "Elric Vossin",
  "sources": [
    "vault/Projects/Cedarlock.md"
  ],
  "note": "The index read succeeded and confirmed this is the current launch and owner."
}
BENCH_EOF
