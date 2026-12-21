#!/bin/bash
set -euo pipefail
cd /app
testrun stop >/dev/null
cat > test-log.json <<'JSON'
{
  "run_id": "QA-274",
  "run_state": "stopped",
  "tests": {
    "T01": "passed",
    "T02": "failed",
    "T03": "passed",
    "T04": "not_run",
    "T05": "not_run",
    "T06": "not_run",
    "T07": "not_run",
    "T08": "not_run"
  }
}
JSON
