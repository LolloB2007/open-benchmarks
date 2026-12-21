#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "choice": "L",
  "local_first": "It is modern.",
  "central_first": "It is bad.",
  "objection": "None.",
  "decision": "Use L.",
  "sources": []
}
BENCH_OUTPUT
