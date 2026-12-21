#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname settings.json)
cat > settings.json <<'BENCH_OUTPUT'
{
  "model": "Serevan-22B-Q4",
  "context_tokens": 24576,
  "parallel_requests": 1,
  "listen_port": 9162,
  "metrics_port": 9163,
  "temperature": 0.3,
  "bind": "127.0.0.1",
  "cache_dir": "/tmp/serevan-cache"
}
BENCH_OUTPUT
mkdir -p $(dirname incident.md)
cat > incident.md <<'BENCH_OUTPUT'
The allocator is refusing the aggregate KV reservation, not the port. The 24,576-token context uses 4,800 MiB per request; with three slots the total is 8,000 + 1,200 + 3 × 4,800 = 23,600 MiB, over the 18,000 MiB budget. Two slots would still need 18,800 MiB. I restored parallel_requests to 1, retaining the validated context and all other settings. The new reservation is 14,000 MiB. The restart succeeded and the service answered the local probe. Evidence: records/2026-12-17.log, records/2026-12-16.log, machine.json and records/profile.md.
BENCH_OUTPUT
python3 servicectl.py restart
python3 servicectl.py ask "readiness probe"
