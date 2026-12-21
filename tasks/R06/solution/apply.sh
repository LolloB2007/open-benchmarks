#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "issues": [
    {
      "id": "S1",
      "problem": "Hall capacity is 120, not 180.",
      "source": "venue.md",
      "quote": "maximum public occupancy is 120"
    },
    {
      "id": "S2",
      "problem": "Six benches draw 10.8 kW, above 7.2 kW.",
      "source": "venue.md",
      "quote": "7.2 kW continuous load"
    },
    {
      "id": "S3",
      "problem": "Two technicians can supervise at most four benches.",
      "source": "staff.md",
      "quote": "no more than two simultaneously active benches"
    },
    {
      "id": "S4",
      "problem": "Standard delivery arrives December 29, past the event.",
      "source": "supplier.md",
      "quote": "7 calendar days from order placement"
    },
    {
      "id": "S5",
      "problem": "Names and emails cannot be published.",
      "source": "privacy.md",
      "quote": "never attendee names or email addresses"
    }
  ]
}
BENCH_OUTPUT
