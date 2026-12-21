#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'manifest.json' <<'BENCH_EOF'
[
  {
    "id": "report-cleanup",
    "triggers": [
      "clean",
      "report",
      "cleanup"
    ],
    "file": "skills/report_export.json"
  },
  {
    "id": "report-export",
    "triggers": [
      "export report"
    ],
    "file": "skills/report_export.json"
  },
  {
    "id": "note-cleanup",
    "triggers": [
      "clean note"
    ],
    "file": "skills/note_cleanup.json"
  },
  {
    "id": "report-review",
    "triggers": [
      "review report"
    ],
    "file": "skills/report_review.json"
  }
]
BENCH_EOF
mkdir -p .
cat > 'diagnosis.md' <<'BENCH_EOF'
The triggers were too strict.
BENCH_EOF
