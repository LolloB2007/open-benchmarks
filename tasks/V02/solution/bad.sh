#!/usr/bin/env bash
set -euo pipefail
cat > answer.json <<'BENCH_OUTPUT'
{
  "model": "Model 01",
  "decision_date": "2031-03-19",
  "source": "vault/mirror/status.md",
  "quote": "The dashboard still lists Model 01.",
  "reason": "The April dashboard mirrors February. The April proposal and rollback draft are unapproved, and Model 06 serves the batch queue."
}
BENCH_OUTPUT
