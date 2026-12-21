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
      "id": "dashboard",
      "source": "notes/old-plan.md",
      "reason": "Add dashboard"
    }
  ],
  "retain": [
    "intake form"
  ]
}
BENCH_OUTPUT
