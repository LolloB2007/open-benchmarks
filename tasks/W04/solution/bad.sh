#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname post.md)
cat > post.md <<'BENCH_OUTPUT'
We are thrilled to announce an incredible journey and a game changer for Copperleaf Repair Society. The event brought hundreds of people together.
BENCH_OUTPUT
