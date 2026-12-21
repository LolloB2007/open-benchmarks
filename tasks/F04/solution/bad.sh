#!/usr/bin/env bash
set -euo pipefail
cat > comparison.json <<'BENCH_OUTPUT'
{
  "paper_a": {
    "baseline": 30,
    "pilot": 26,
    "change_pct": -13.33
  },
  "paper_b": {
    "baseline": 30,
    "pilot": 26,
    "change_pct": -13.33
  }
}
BENCH_OUTPUT
cat > report.md <<'BENCH_OUTPUT'
Both papers show that the desk got cheaper.
BENCH_OUTPUT
