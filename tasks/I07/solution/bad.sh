#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname review.json)
cat > review.json <<'BENCH_OUTPUT'
{
  "findings": [
    {
      "location": "Title",
      "observation": "Title is too large."
    },
    {
      "location": "Legend",
      "observation": "Every bar must use the same color."
    }
  ]
}
BENCH_OUTPUT
