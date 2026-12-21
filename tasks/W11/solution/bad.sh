#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname synthese.md)
cat > synthese.md <<'BENCH_OUTPUT'
Je trouve que ces bibliothèques sont une excellente idée. À mon avis, la mairie doit agir immédiatement.
BENCH_OUTPUT
