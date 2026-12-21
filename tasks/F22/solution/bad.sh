#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname cv.md)
cat > cv.md <<'BENCH_OUTPUT'
Senior Data Analyst, Willow Loom Repair Lab
- Developed production SQL dashboards and led a team of analysts.
- Automated inventory with Python.
BENCH_OUTPUT
