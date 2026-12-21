#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'intake.json' <<'BENCH_EOF'
[
  {
    "ticket_id": "IT-73",
    "requester": "Veda Norrick",
    "department": "conservation",
    "item": "humidity tags",
    "quantity": 6,
    "needed_by": "2026-12-18",
    "delivery_location": "cabinet C",
    "approved": true
  },
  {
    "ticket_id": "IT-74",
    "requester": "Merrin Dask",
    "department": "visitor services",
    "item": "badge printer",
    "quantity": 1,
    "needed_by": null,
    "delivery_location": "front desk",
    "approved": false
  },
  {
    "ticket_id": "IT-75",
    "requester": "Torren Vey",
    "department": null,
    "item": "cable ties",
    "quantity": null,
    "needed_by": "2026-12-22",
    "delivery_location": null,
    "approved": null
  }
]
BENCH_EOF
