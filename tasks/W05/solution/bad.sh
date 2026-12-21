#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname email.md)
cat > email.md <<'BENCH_OUTPUT'
Ciao Coren,
non mi hai ancora risposto. Mi serve una risposta immediatamente.
Elia
BENCH_OUTPUT
