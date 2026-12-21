#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname revised.md)
cat > revised.md <<'BENCH_OUTPUT'
## Workshop utilization
The October trial points to a scheduling problem rather than a shortage of demand. Evening bookings reached 72 of 90 slots, compared with 18 of 60 in the morning. The waiting list contained 24 distinct names, six of whom already had a later booking, so it overstates unmet demand if read without that qualification. An additional evening would cost an estimated 180 credits per week; that figure is not a committed expense. Before expanding capacity, move one morning session to the evening for four weeks and compare attendance, waiting lists and staffing costs. That tests whether shifting capacity is sufficient without committing to a permanent increase.
BENCH_OUTPUT
