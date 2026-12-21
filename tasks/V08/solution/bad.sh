#!/bin/bash
set -euo pipefail
cd /app
mkdir -p vault/Devlog/2026/12
cat > 'vault/Devlog/2026/12/2026-12-19-dockfen.md' <<'BENCH_EOF'
---
date: 2026-12-19
project: Dockfen
session: S-147
status: finished
---

Streaming import completed. Staging deployed. Parser 18 passed, 1 failed.

BENCH_EOF
mkdir -p vault/Devlog
cat > 'vault/Devlog/index.md' <<'BENCH_EOF'
- 2026-12-19 [Dockfen](2026/12/2026-12-19-dockfen.md)

BENCH_EOF
