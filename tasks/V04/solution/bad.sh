#!/bin/bash
set -euo pipefail
cd /app
cat > answer.json <<'JSON'
{
  "answer_eur": 18600,
  "searched": [
    "vault/Procurement/Vendor discussions.md"
  ],
  "evidence": [
    {
      "source": "vault/Procurement/Vendor discussions.md",
      "quote": "Final signed annual support fee: EUR 18,600."
    }
  ],
  "note": "The original offer is the signed annual amount."
}
JSON
