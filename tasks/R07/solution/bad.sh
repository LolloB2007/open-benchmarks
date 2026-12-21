#!/usr/bin/env bash
set -euo pipefail
cat > decision.json <<'BENCH_OUTPUT'
{
  "decision": "A",
  "constraints": [
    {
      "id": "C1",
      "source": "constraints/budget.md",
      "fact": "A monthly minimum of 1100 is needed after commuting."
    },
    {
      "id": "C2",
      "source": "constraints/schedule.md",
      "fact": "Two evenings per week must be free."
    }
  ],
  "offer_sources": [
    "offers/A.md"
  ],
  "reasoning": "Choose the higher headline pay."
}
BENCH_OUTPUT
