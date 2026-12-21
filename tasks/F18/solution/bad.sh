#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname answer.json)
cat > answer.json <<'BENCH_OUTPUT'
{
  "claims": [
    {
      "id": "C1",
      "claim": "Licence reduced marginal cost of extra cargo and encouraged more coastal trips.",
      "source": "readings/export-statistics.md",
      "quote": "The licence cost the same whether a vessel unloaded a full hold or a few sacks."
    }
  ],
  "synthesis": "Exports doubled according to the statistical appendix."
}
BENCH_OUTPUT
