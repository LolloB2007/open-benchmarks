#!/usr/bin/env bash
set -euo pipefail
cat > answer.json <<'BENCH_OUTPUT'
{
  "model": "Model 04",
  "decision_date": "2031-03-19",
  "source": "vault/decisions/02.md",
  "quote": "Starting today, Model 04 is the daily default for document intake.",
  "reason": "The April dashboard mirrors February. The April proposal and rollback draft are unapproved, and Model 06 serves the batch queue."
}
BENCH_OUTPUT
