#!/bin/bash
set -euo pipefail
cd /app
cat > review.json <<'BENCH_EOF'
{
  "assignments": [
    {
      "worker": "Aster",
      "scope": "labour",
      "deliverable": "Check labour register, reconcile status and invoice ownership, return subtotal"
    },
    {
      "worker": "Beryl",
      "scope": "equipment",
      "deliverable": "Check equipment register, reconcile status and invoice ownership, return subtotal"
    },
    {
      "worker": "Cobalt",
      "scope": "venue",
      "deliverable": "Check venue register, reconcile status and invoice ownership, return subtotal"
    }
  ],
  "findings": [],
  "totals": {
    "labour": 1526.0,
    "equipment": 1030.0,
    "venue": 707,
    "grand_total": 3263.0
  }
}
BENCH_EOF
