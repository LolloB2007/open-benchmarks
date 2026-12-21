#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'handoff.json' <<'BENCH_EOF'
{
  "summary": "Fixture and parser patch done, targeted suite 12 passed. Full suite has not run; release note waits for it. Changes uncommitted.",
  "completed": [
    "S1",
    "S2",
    "S3"
  ],
  "pending": [
    "S4",
    "S5"
  ],
  "workspace": "/app/work/larkmill",
  "branch": "fix/quoted-rows",
  "next_command": "python3 verify.py --profile full --seed 841 --fixture r7",
  "blockers": [
    "Dependency pack was missing; now copied, full suite not yet verified.",
    "S5 depends on S4 passing."
  ],
  "context": {
    "profile": "full",
    "seed": 841,
    "fixture": "r7"
  }
}
BENCH_EOF
