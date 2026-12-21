#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname updated.json)
cat > updated.json <<'BENCH_OUTPUT'
{
  "applications": [
    {
      "id": "A11",
      "company": "Pewter Reed",
      "role": "Operations placement",
      "status": "submitted",
      "fit": 5
    },
    {
      "id": "A12",
      "company": "Mossbell Works",
      "role": "Planning placement",
      "status": "assessment completed",
      "fit": 4
    },
    {
      "id": "A13",
      "company": "Wren Forge",
      "role": "Data placement",
      "status": "assessment pending",
      "fit": 5,
      "deadline": "2026-12-21 18:00"
    },
    {
      "id": "A14",
      "company": "Clay Nook",
      "role": "Design placement",
      "status": "rejected",
      "fit": 3
    },
    {
      "id": "A15",
      "company": "Burr Lantern",
      "role": "Operations placement",
      "status": "interview pending",
      "fit": 5,
      "deadline": "2026-12-21 12:00",
      "interview": "2026-12-22 11:00"
    },
    {
      "id": "A16",
      "company": "Loam Spoke",
      "role": "Planning placement",
      "status": "assessment pending",
      "fit": 2,
      "deadline": "2026-12-21 18:00"
    },
    {
      "id": "A17",
      "company": "Hazel Grit",
      "role": "Research placement",
      "status": "submitted",
      "fit": 4
    }
  ],
  "totals": {
    "submitted": 7,
    "active": 6,
    "rejected": 1,
    "assessment_pending": 2,
    "interview_pending": 1
  },
  "priorities": [
    {
      "id": "A15",
      "action": "Confirm interview",
      "deadline": "2026-12-21 12:00"
    },
    {
      "id": "A13",
      "action": "Complete technical assessment",
      "deadline": "2026-12-21 18:00"
    },
    {
      "id": "A16",
      "action": "Complete technical assessment",
      "deadline": "2026-12-21 18:00"
    }
  ]
}
BENCH_OUTPUT
