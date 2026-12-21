#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "choice": "L",
  "local_first": "Keeps capture available in basements; durable queued edits protect against an office outage. Reconciliation and local security add implementation work.",
  "central_first": "One authoritative history and existing validator simplify the sprint, but requires offline capture fallback or reliable coverage.",
  "objection": "The strongest objection to local-first is concurrent editing and a one-sprint budget. Preserve every version; limit automatic merge to nonoverlapping fields and let the supervisor resolve the rest.",
  "decision": "Pilot L on managed devices with queued encryption and confirmed-sync deletion; measure conflicts and implementation readiness. If the queue is not durable, use central-first with a verified offline capture fallback.",
  "sources": [
    "pages/field.md",
    "pages/audit.md",
    "pages/ops.md",
    "pages/pilot.md",
    "pages/security.md"
  ]
}
BENCH_OUTPUT
