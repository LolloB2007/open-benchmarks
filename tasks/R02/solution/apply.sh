#!/usr/bin/env bash
set -euo pipefail
cat > answer.json <<'BENCH_OUTPUT'
{
  "gaps": [
    {
      "id": "retry",
      "reason": "Reuse a stable request ID so a retry cannot reserve a second slot.",
      "source": "components/slots.md"
    },
    {
      "id": "local-time",
      "reason": "Compute weekly boundaries in the desk local time and keep the export command.",
      "source": "components/reports.md"
    },
    {
      "id": "empty",
      "reason": "Handle an empty schedule as a normal offline state with a clear message.",
      "source": "components/offline.md"
    }
  ],
  "retain": [
    "intake form",
    "slot ledger",
    "weekly export command",
    "audit log"
  ]
}
BENCH_OUTPUT
