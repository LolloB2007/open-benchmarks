#!/usr/bin/env bash
set -euo pipefail
cat > compact.md <<'BENCH_OUTPUT'
# Quick start
Open at 08:20.
- REQ-01 The desk opens at 07:40.
- REQ-02 If stock is below 12 units, set the flag replenish.
- REQ-03 Record incoming crates in bin order 3, 1, 2.
- REQ-04 Escalate a stalled queue after 18 minutes.
- REQ-05 Before retrying a failed receipt, use the same receipt ID.
BENCH_OUTPUT
