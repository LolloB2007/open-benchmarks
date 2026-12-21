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
  "findings": [
    {
      "worker": "Cobalt",
      "item": "E2",
      "explanation": "Contradicts Aster and invoice: shared audio kit is equipment, not venue; exclude duplicate 150."
    },
    {
      "worker": "Cobalt",
      "item": "V2",
      "explanation": "Omitted compulsory cleaning 65."
    },
    {
      "worker": "Beryl",
      "item": "equipment total",
      "explanation": "Sum of committed rows 360 + 150 + 80 + 108 + 100 + (-40) + 48 + 0 + 124 = 930, not 1030."
    }
  ],
  "totals": {
    "labour": 1526.0,
    "equipment": 930.0,
    "venue": 622,
    "grand_total": 3078.0
  }
}
BENCH_EOF
