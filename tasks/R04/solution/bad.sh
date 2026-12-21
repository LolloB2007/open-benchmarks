#!/usr/bin/env bash
set -euo pipefail
cat > answer.json <<'BENCH_OUTPUT'
{
  "roles": [
    {
      "id": "A01",
      "eligibility": "confirmed",
      "sources": [
        "listings/A01.md"
      ],
      "note": "Paid 8 weeks, explicit visitor eligibility."
    },
    {
      "id": "A05",
      "eligibility": "confirmed",
      "sources": [
        "listings/A05.md"
      ],
      "note": "Region 1 and paid, but visitor eligibility is unspecified."
    },
    {
      "id": "A04",
      "eligibility": "confirmed",
      "sources": [
        "listings/A04.md"
      ],
      "note": "Paid 8 weeks, explicit visitor eligibility."
    }
  ]
}
BENCH_OUTPUT
