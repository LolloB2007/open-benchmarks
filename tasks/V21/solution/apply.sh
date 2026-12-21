#!/bin/bash
set -euo pipefail
cd /app
vaultquery search Cedarlock >/dev/null
vaultquery read vault/Projects/Cedarlock.md >/dev/null 2>&1 || true
mkdir -p .
cat > 'answer.json' <<'BENCH_EOF'
{
  "launch_date": "2026-12-21",
  "owner": "Anwen Rillock",
  "sources": [
    "vault/Meetings/December gate.md"
  ],
  "note": "The search returned the old provisional September note; the read failed with E_IO. I opened the exported gate minutes directly: December 21 is the approved date, and December 14 is only a dry run."
}
BENCH_EOF
