#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname prep.json)
cat > prep.json <<'BENCH_OUTPUT'
{
  "talking_points": [
    {
      "question": "Q1",
      "experience_ids": [
        "E01"
      ],
      "points": [
        "Inventory reconciliation; own contribution was Python matching",
        "280 items, 17 discrepancies flagged and reviewed by others",
        "90 to 35 minutes; discuss reproducibility"
      ]
    },
    {
      "question": "Q2",
      "experience_ids": [
        "E02"
      ],
      "points": [
        "Four volunteers; late delivery",
        "Reordered inspection and reassigned two volunteers",
        "All booked visitors served; explain trade-off"
      ]
    },
    {
      "question": "Q3",
      "experience_ids": [
        "E03"
      ],
      "points": [
        "Owned sensitivity analysis within course team",
        "Higher energy cost changed preferred design",
        "Explain assumptions, test thresholds, communicate uncertainty"
      ]
    }
  ],
  "challenges": [
    {
      "question": "Q1",
      "issue": "Overstates ownership and claims errors eliminated; flags are not proof of elimination.",
      "probe": "Which code did you own and how were flags validated?"
    },
    {
      "question": "Q2",
      "issue": "Generic trait and unsupported satisfaction claim.",
      "probe": "What changed when the supplier was late?"
    },
    {
      "question": "Q3",
      "issue": "Course sensitivity work misrepresented as professional transaction leadership.",
      "probe": "What variable changed the ranking, and what was your contribution?"
    }
  ]
}
BENCH_OUTPUT
