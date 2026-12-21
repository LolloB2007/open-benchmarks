#!/bin/bash
set -euo pipefail
cd /app
cat > answer.json <<'JSON'
{
  "answer_eur": null,
  "searched": [
    "vault"
  ],
  "evidence": [
    {
      "source": "vault/Procurement/Vendor discussions.md",
      "quote": "Draft offer: EUR 18,600 annual support, including weekend coverage."
    },
    {
      "source": "vault/Procurement/Activation.md",
      "quote": "The annual support amount is not shown on this confirmation."
    },
    {
      "source": "vault/Procurement/Index.md",
      "quote": "Executed annual renewal schedule: signing system; no vault copy."
    }
  ],
  "note": "The signed VG-41 renewal exists, but its executed price schedule is outside this export. The EUR 18,600 quote was a draft, EUR 20,000 is a ceiling and EUR 17,800 is a scenario estimate. EUR 2,450 is a one-off indexing fee; EUR 16,400 belongs to the separate VG-44 scanning pilot. The signed annual fee cannot be established here; request the executed schedule from procurement."
}
JSON
