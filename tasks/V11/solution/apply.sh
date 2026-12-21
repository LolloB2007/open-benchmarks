#!/bin/bash
set -euo pipefail
cd /app
mkdir -p vault/Research
cat > 'vault/Research/Combined.json' <<'BENCH_EOF'
[
  {
    "id": "C-01",
    "claim": "The pilot has 24 sensor nodes.",
    "authors": [
      "Mira"
    ]
  },
  {
    "id": "C-02",
    "claim": "The uplink uses a 15-minute reporting interval.",
    "authors": [
      "Mira",
      "Soren"
    ]
  },
  {
    "id": "C-03",
    "claim": "The indoor trial lost 3 packets out of 120.",
    "authors": [
      "Mira"
    ]
  },
  {
    "id": "C-04",
    "claim": "The pilot excludes the north wing.",
    "authors": [
      "Mira",
      "Tess"
    ]
  },
  {
    "id": "C-05",
    "claim": "The gateway stores data locally for 48 hours.",
    "authors": [
      "Soren"
    ]
  },
  {
    "id": "C-06",
    "claim": "The 48-hour buffer is not a retention policy.",
    "authors": [
      "Tess"
    ]
  },
  {
    "id": "C-07",
    "claim": "The outdoor trial is scheduled for 2026-12-22.",
    "authors": [
      "Tess"
    ]
  },
  {
    "id": "C-08",
    "claim": "A 30-minute interval was tested only in the lab.",
    "authors": [
      "Soren",
      "Tess"
    ]
  }
]
BENCH_EOF
