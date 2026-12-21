#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'technical.md' <<'BENCH_EOF'
Use 100-page batches and parallel printing; 240 seconds total.
BENCH_EOF
mkdir -p .
cat > 'incident.md' <<'BENCH_EOF'
Looks like the coordinator finally found a way to avoid meetings! They will be fine.
BENCH_EOF
