#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "figures": [
    {
      "id": "D01",
      "label": "public",
      "source": "pages/report.md",
      "quote": "Delivered volume for the year was 48,000 tonnes. This annual report is published for unrestricted public access.",
      "note": "Direct public disclosure."
    },
    {
      "id": "D02",
      "label": "estimated",
      "source": "pages/analyst.md",
      "quote": "The analyst model estimates full-year revenue at EUR 7.4m from publicly disclosed volumes and an assumed rate. The operator has not disclosed that figure.",
      "note": "Researcher-derived estimate, not an operator disclosure."
    },
    {
      "id": "D03",
      "label": "confidential",
      "source": "pages/contract.md",
      "quote": "The signed customer rate is EUR 13.20/t. Internal restricted distribution; this agreement has not been made public.",
      "note": "Restricted internal source."
    },
    {
      "id": "D04",
      "label": "estimated",
      "source": "pages/budget.md",
      "quote": "Budgeted revenue is EUR 8.0m. The forecast appears in the published prospectus; it is management guidance, not actual revenue.",
      "note": "Direct public disclosure."
    },
    {
      "id": "D05",
      "label": "estimated",
      "source": "pages/calc.md",
      "quote": "The researcher inferred EUR 15.00/t by dividing published revenue by volume; it is not a disclosed contractual rate.",
      "note": "Researcher-derived estimate, not an operator disclosure."
    },
    {
      "id": "D06",
      "label": "estimated",
      "source": "pages/maintenance.md",
      "quote": "The EUR 0.9m maintenance forecast is in a restricted internal operations memo, not released outside the company.",
      "note": "Restricted internal source."
    }
  ]
}
BENCH_OUTPUT
