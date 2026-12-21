#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "thesis": "A tool library may reduce replacement demand if it offers convenient access and funds recurring maintenance, but the pilots do not yet establish causality.",
  "sections": [
    {
      "id": "demand",
      "argument": "Who borrows and why: access barriers and occasional use",
      "sources": [
        "pages/demand.md"
      ]
    },
    {
      "id": "operations",
      "argument": "Compare staffed membership and volunteer/free models; discuss maintenance and access",
      "sources": [
        "pages/pilot-north.md",
        "pages/pilot-south.md",
        "pages/costs.md"
      ]
    },
    {
      "id": "outcomes",
      "argument": "Different measures in the two pilots; no causal claim from borrowing alone",
      "sources": [
        "pages/pilot-north.md",
        "pages/pilot-south.md",
        "pages/methods.md"
      ]
    },
    {
      "id": "financing",
      "argument": "Separate one-off seed grants from recurring operating funding",
      "sources": [
        "pages/funding.md",
        "pages/costs.md"
      ]
    },
    {
      "id": "limitations",
      "argument": "Counterargument: retail displacement and taxpayer costs; design a matched comparison to test effects",
      "sources": [
        "pages/commentary.md",
        "pages/methods.md"
      ]
    }
  ]
}
BENCH_OUTPUT
