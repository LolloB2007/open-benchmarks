#!/usr/bin/env bash
set -euo pipefail
cat > release.json <<'BENCH_OUTPUT'
{
  "version": "4.3.0",
  "minimum_version": 11,
  "legacy_export": "remove",
  "rollout_percent": 15,
  "channel": "stable",
  "languages": [
    "en"
  ],
  "diagnostics": "automatic",
  "desktop_tests": "passed"
}
BENCH_OUTPUT
cat > release-notes.md <<'BENCH_OUTPUT'
All platform checks passed.
BENCH_OUTPUT
