#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'manifest.json' <<'BENCH_EOF'
[
  {
    "id": "report-cleanup",
    "triggers": [
      "clean report",
      "report cleanup"
    ],
    "file": "skills/report_cleanup.json"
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
The manifest’s report-cleanup entry points to skills/report_clean.json, which does not exist. The actual descriptor is skills/report_cleanup.json. The loader falls back to general response when opening the missing file. Corrected only the manifest path.

BENCH_EOF
