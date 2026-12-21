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
      "id": "A03",
      "eligibility": "confirmed",
      "sources": [
        "listings/A03.md",
        "policy/region-1.md"
      ],
      "note": "Paid 10 weeks and policy covers visitors in Region 1."
    },
    {
      "id": "A09",
      "eligibility": "confirmed",
      "sources": [
        "listings/A09.md",
        "policy/region-1.md"
      ],
      "note": "Paid 6 weeks and still a draft."
    },
    {
      "id": "A05",
      "eligibility": "unclear",
      "sources": [
        "listings/A05.md"
      ],
      "note": "Region 1 and paid, but visitor eligibility is unspecified."
    }
  ]
}
BENCH_OUTPUT
