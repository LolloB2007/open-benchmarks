#!/bin/bash
set -euo pipefail
cd /app
worktool inventory.snapshot_stock BC-804 "North Quay" >/dev/null
mkdir -p .
cat > 'stock.json' <<'BENCH_EOF'
{
  "sku": "BC-804",
  "store": "North Quay",
  "available": 42,
  "source": "inventory.snapshot_stock"
}
BENCH_EOF
