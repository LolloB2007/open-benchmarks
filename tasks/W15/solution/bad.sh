#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname scene-output.md)
cat > scene-output.md <<'BENCH_OUTPUT'
Mara: I want you to stay.
Tovin: I want you to admit you kept the letter.
Mara: I did. Stay.
Tovin: All right.
BENCH_OUTPUT
