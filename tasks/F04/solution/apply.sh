#!/usr/bin/env bash
set -euo pipefail
cat > comparison.json <<'BENCH_OUTPUT'
{
  "paper_a": {
    "baseline": 30,
    "pilot": 26,
    "change_pct": -13.3333
  },
  "paper_b": {
    "baseline": 33.3333,
    "pilot": 40,
    "change_pct": 20
  }
}
BENCH_OUTPUT
cat > report.md <<'BENCH_OUTPUT'
Report A asks about recurring desk costs. Labour plus parts divided by all completions falls from 30 to 26 credits, down 13.33%. Report B asks about the launch period. It includes training and setup and counts only cases still closed, so its cost rises from 33.33 to 40 credits, up 20%. Neither computation establishes a lasting difference. Case severity was unscored and remote intake may change the mix. Follow-up length differs, and launch charges may disappear once the service is established.
BENCH_OUTPUT
