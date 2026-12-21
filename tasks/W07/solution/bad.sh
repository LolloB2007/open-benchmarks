#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname reply.md)
cat > reply.md <<'BENCH_OUTPUT'
Hi Orla,
Yes, count us in for 19 January. We guarantee 20 volunteers and exclusive branding.
Remi
BENCH_OUTPUT
