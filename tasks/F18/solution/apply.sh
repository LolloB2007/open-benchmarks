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
      "source": "readings/harbor.md",
      "quote": "The licence cost the same whether a vessel unloaded a full hold or a few sacks."
    },
    {
      "id": "C2",
      "claim": "Pier diversion prevents inferring aggregate growth from the basin series.",
      "source": "readings/harbor.md",
      "quote": "The aggregate series in the surviving ledger does not separate diverted traffic from new business."
    },
    {
      "id": "C3",
      "claim": "Receipt-backed advances relaxed the need for immediate sale.",
      "source": "readings/credit.md",
      "quote": "A merchant no longer had to sell a cargo immediately to finance the next purchase."
    },
    {
      "id": "C4",
      "claim": "Credit was selective rather than universal.",
      "source": "readings/credit.md",
      "quote": "The advances were available only to members who could supply approved receipts."
    },
    {
      "id": "C5",
      "claim": "Rail shortened journeys and opened markets.",
      "source": "readings/rail.md",
      "quote": "It reduced the inland journey from a two-day cart trip to a same-day delivery."
    },
    {
      "id": "C6",
      "claim": "Harvest recovery confounds a simple before/after comparison.",
      "source": "readings/rail.md",
      "quote": "A comparison of 1880 with 1884 consequently mixes changes in agricultural supply with transport effects."
    }
  ],
  "synthesis": "Together these changes could reduce transaction, financing and transport frictions, unevenly across firms. Neither the diverted basin traffic nor the association archive nor the harvest comparison identifies a port-wide causal effect."
}
BENCH_OUTPUT
