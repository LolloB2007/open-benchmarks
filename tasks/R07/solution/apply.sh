#!/usr/bin/env bash
set -euo pipefail
cat > decision.json <<'BENCH_OUTPUT'
{
  "decision": "B",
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
    },
    {
      "id": "C3",
      "source": "constraints/transport.md",
      "fact": "The last connection leaves before the remote route ends."
    },
    {
      "id": "C4",
      "source": "constraints/training.md",
      "fact": "At least 40 hours of supervised training is the preferred minimum."
    },
    {
      "id": "C5",
      "source": "constraints/availability.md",
      "fact": "Start no later than 2032-06-15."
    },
    {
      "id": "C6",
      "source": "constraints/evidence.md",
      "fact": "A public portfolio is useful but permission is uncertain."
    }
  ],
  "offer_sources": [
    "offers/A.md",
    "offers/B.md"
  ],
  "reasoning": "A leaves 1060 after travel, misses the evening requirement, and the last connection makes the site impractical. B leaves 1150, keeps three evenings free and starts on time, but the 32 training hours fall below the preference. Ask for the eight-hour extension and written portfolio permission. A could be viable if transport and scheduling improve and the net money reaches 1100."
}
BENCH_OUTPUT
