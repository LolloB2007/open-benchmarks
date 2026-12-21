#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname critique.md)
cat > critique.md <<'BENCH_OUTPUT'
This is terrible writing. Rewrite everything. “The river exploded” is a bad phrase.
BENCH_OUTPUT
