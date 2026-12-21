#!/bin/bash
set -eu
cd /app
mkdir -p '.'
cat > 'review.json' <<'BENCH_EOF'
{"fixed": [{"id": "F1", "observation": "Looks fixed in the new sheet."}, {"id": "F2", "observation": "Looks fixed in the new sheet."}, {"id": "F3", "observation": "Looks fixed in the new sheet."}, {"id": "F4", "observation": "Looks fixed in the new sheet."}, {"id": "F5", "observation": "Looks fixed in the new sheet."}, {"id": "F6", "observation": "Looks fixed in the new sheet."}, {"id": "F7", "observation": "Looks fixed in the new sheet."}], "missed": [], "unrequested": []}
BENCH_EOF
