#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'plan.json' <<'BENCH_EOF'
{
  "date": "2026-12-21",
  "schedule": [
    {
      "id": "C1",
      "start": "09:00",
      "end": "09:30"
    },
    {
      "id": "T1",
      "start": "09:30",
      "end": "10:15"
    },
    {
      "id": "T3",
      "start": "10:15",
      "end": "10:45"
    },
    {
      "id": "C2",
      "start": "11:00",
      "end": "11:30"
    },
    {
      "id": "T7",
      "start": "11:30",
      "end": "12:00"
    },
    {
      "id": "C3",
      "start": "12:30",
      "end": "13:15"
    },
    {
      "id": "T2",
      "start": "13:30",
      "end": "14:30"
    },
    {
      "id": "C4",
      "start": "15:00",
      "end": "16:00"
    }
  ],
  "open": [
    "T1",
    "T2",
    "T3",
    "T7",
    "T8"
  ],
  "note": "T8 remains open but blocked until Tuesday; T3 reopened, T4 and T5 done, T6 cancelled. T2 ends before the review buffer."
}
BENCH_EOF
