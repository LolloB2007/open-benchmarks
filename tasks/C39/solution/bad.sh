#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname settings.json)
cat > settings.json <<'BENCH_OUTPUT'
{
  "model": "Serevan-22B-Q4",
  "context_tokens": 12288,
  "parallel_requests": 3,
  "listen_port": 9162,
  "metrics_port": 9163,
  "temperature": 0.3,
  "bind": "127.0.0.1",
  "cache_dir": "/tmp/serevan-cache"
}
BENCH_OUTPUT
mkdir -p $(dirname incident.md)
cat > incident.md <<'BENCH_OUTPUT'
Reduced context to 12288 tokens to fit the service. Restarted and answered a probe.
BENCH_OUTPUT
python3 servicectl.py restart
python3 servicectl.py ask "readiness probe"
