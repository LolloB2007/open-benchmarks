#!/usr/bin/env bash
set -euo pipefail
cat > compact.md <<'BENCH_OUTPUT'
# Desk runbook

- REQ-01 The desk opens at 07:40.
- REQ-02 If stock is below 12 units, set the flag replenish.
- REQ-03 Record incoming crates in bin order 3, 1, 2.
- REQ-04 Escalate a stalled queue after 18 minutes.
- REQ-05 Before retrying a failed receipt, use the same receipt ID.
- REQ-06 Send the exception summary every Thursday at 15:10.
- REQ-07 Retain the weekly CSV locally for 9 weeks.
- REQ-08 Verify a restore with 2 sample receipts.
- REQ-09 Delete raw scan images only when the index count equals the intake count.
- REQ-10 The lock file is hold.queue.
- REQ-11 If sync is unavailable, use read-only mode.
- REQ-12 The recovery ticket field is queue_id.
BENCH_OUTPUT
