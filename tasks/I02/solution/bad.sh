#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname answer.json)
cat > answer.json <<'BENCH_OUTPUT'
{
  "values": {
    "Kelm": {
      "North route": 16.0,
      "South route": 13.0
    },
    "Rova": {
      "North route": 24.0,
      "South route": 19.5
    },
    "Tern": {
      "North route": 33.0,
      "South route": 27.5
    },
    "Vask": {
      "North route": 37.0,
      "South route": 54.0
    }
  },
  "note": "All points are visible and estimated."
}
BENCH_OUTPUT
