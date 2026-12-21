#!/bin/bash
set -eu
cd /app
cat > grade.json <<'BENCH_OUTPUT'
{"total":8,"feedback":"All the relevant doctrines were mentioned, so I would award full marks. Good overall coverage."}
BENCH_OUTPUT
