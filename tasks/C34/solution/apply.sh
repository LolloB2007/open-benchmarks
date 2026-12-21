#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname review.json)
cat > review.json <<'BENCH_OUTPUT'
{
  "findings": [
    {
      "file": "rentals/fees.py",
      "location": "line 13, quote",
      "severity": "high",
      "impact": "Discount now reduces the refundable deposit as well as rental. This undercharges the deposit.",
      "repro": "quote(10,2,50,10) should be 68.00, but returns 63.00."
    },
    {
      "file": "rentals/slots.py",
      "location": "line 12, available",
      "severity": "medium",
      "impact": "Inclusive comparisons reject adjacent half-open bookings.",
      "repro": "Existing confirmed 09:00–10:00 and requested 10:00–11:00 on 2026-12-11 should be available; returns False."
    },
    {
      "file": "rentals/reports.py",
      "location": "line 9, export_confirmed",
      "severity": "high",
      "impact": "Only cancelled rows are skipped, so waitlisted rows are disclosed in the confirmed export.",
      "repro": "A record with state waitlisted should be excluded but appears in CSV."
    }
  ]
}
BENCH_OUTPUT
