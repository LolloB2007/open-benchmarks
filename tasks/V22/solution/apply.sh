#!/usr/bin/env bash
set -euo pipefail
cat > release.json <<'BENCH_OUTPUT'
{
  "version": "4.2.0",
  "minimum_version": 12,
  "legacy_export": "keep-one-release",
  "rollout_percent": 20,
  "channel": "preview",
  "languages": [
    "en",
    "it"
  ],
  "diagnostics": "opt-in",
  "desktop_tests": "not run"
}
BENCH_OUTPUT
cat > release-notes.md <<'BENCH_OUTPUT'
Version 4.2.0 requires runtime 12 or later and retains the old export for one release.
The English and Italian build will start on the preview channel at a 20% rollout.
Diagnostics are opt-in. Desktop tests have not run.
BENCH_OUTPUT
