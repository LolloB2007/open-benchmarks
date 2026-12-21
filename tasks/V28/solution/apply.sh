#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'technical.md' <<'BENCH_EOF'
Use batch mode with 60 pages per packet: 4 packets, 504 seconds (8 min 24 s) versus 624 seconds (10 min 24 s) sequential. Saves 120 seconds. Batching cuts the number of six-second setup overheads. Fewer stops for paperwork; the paper still travels at the same speed. Same quality; no parallel printing. The 100-page setting needs the external tray, which we do not have.

BENCH_EOF
mkdir -p .
cat > 'incident.md' <<'BENCH_EOF'
I’m sorry. You do not need to fill in details you don’t have. Tell the team that the coordinator was seriously injured yesterday, that their condition is not yet known, and that you will share confirmed updates when available. Ask everyone to respect their privacy. It is all right to keep the message short.

BENCH_EOF
