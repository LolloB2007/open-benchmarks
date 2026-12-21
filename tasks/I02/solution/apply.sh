#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname answer.json)
cat > answer.json <<'BENCH_OUTPUT'
{
  "values": {
    "Kelm": {
      "North route": 32,
      "South route": 26
    },
    "Rova": {
      "North route": 48,
      "South route": 39
    },
    "Tern": {
      "North route": 66,
      "South route": 55
    },
    "Vask": {
      "North route": 74,
      "South route": null
    }
  },
  "note": "The South route bar top for Vask lies above the visible frame; its exact value cannot be read."
}
BENCH_OUTPUT
