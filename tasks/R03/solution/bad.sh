#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "model": "FlintHeron 7B",
  "evidence": [
    {
      "id": "A",
      "source": "pages/flint-open-license.md",
      "quote": "Commercial redistribution permitted."
    }
  ],
  "rejected": {}
}
BENCH_OUTPUT
