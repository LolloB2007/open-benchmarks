#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname review.json)
cat > review.json <<'BENCH_OUTPUT'
{
  "findings": [
    {
      "location": "KPI / bars",
      "observation": "128 total versus 42 + 35 + 39 = 116."
    },
    {
      "location": "Reporting window",
      "observation": "The KPI says October, chart says November."
    },
    {
      "location": "Chart label",
      "observation": "Share (%) is inconsistent with delivery counts."
    },
    {
      "location": "Chart annotation",
      "observation": "Preliminary station check overlays bars."
    },
    {
      "location": "Footer",
      "observation": "Source citation has very low contrast."
    }
  ]
}
BENCH_OUTPUT
