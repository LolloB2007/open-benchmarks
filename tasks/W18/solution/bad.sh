#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname README.md)
cat > README.md <<'BENCH_OUTPUT'
# Binlog
Install the dependencies and start the server.
```bash
python3 missing.py
```
BENCH_OUTPUT
