#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname answer.json)
cat > answer.json <<'BENCH_OUTPUT'
{
  "poster": {
    "title": "Forum delle Officine",
    "date": "2026-11-18",
    "seats": 48
  },
  "note": {
    "responsible": "Mara Vellin",
    "deposit_eur": 36
  }
}
BENCH_OUTPUT
