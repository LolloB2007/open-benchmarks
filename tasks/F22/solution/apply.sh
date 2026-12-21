#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname cv.md)
cat > cv.md <<'BENCH_OUTPUT'
**Student Assistant (Volunteer), Willow Loom Repair Lab | Sep–Nov 2026**
- Built a Python reconciliation script for 240 inventory records, flagging 14 discrepancies for supervisor review; 11 corrections were confirmed.
- Reduced weekly manual review time from 70 to 30 minutes using CSV-based automation and spreadsheet checks.
- Documented the workflow in a usage guide and demonstrated it to three volunteers.
BENCH_OUTPUT
