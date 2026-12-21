#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname grade.json)
cat > grade.json <<'BENCH_OUTPUT'
{
  "marks": {
    "A": {
      "mark": 1,
      "reason": "Identifies 90-credit offer and deadline."
    },
    "B": {
      "mark": 0,
      "reason": "Says receipt language does not displace posting."
    },
    "C": {
      "mark": 0,
      "reason": "Concludes Thursday posting formed a contract instead of treating Monday arrival as late."
    },
    "D": {
      "mark": 1,
      "reason": "Correctly identifies inbox arrival at 18:02 as late."
    },
    "E": {
      "mark": 1,
      "reason": "Calls the 95 message a fresh offer."
    },
    "F": {
      "mark": 1,
      "reason": "Recognizes the conditional reply as a counteroffer."
    },
    "G": {
      "mark": 1,
      "reason": "Correctly rejects silence as assent."
    },
    "H": {
      "mark": 0,
      "reason": "Incorrectly treats nonconforming delivery as acceptance despite immediate return."
    }
  },
  "total": 5,
  "feedback": "Good identification of the new offer, conditional acceptance and email timing. Revisit the express receipt condition, then apply matching acceptance to the delivery without the case. No contract formed."
}
BENCH_OUTPUT
