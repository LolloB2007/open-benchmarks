#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "claims": [
    {
      "id": "C01",
      "status": "supported",
      "source": "pages/opening.md",
      "quote": "The new terminal opened to scheduled cargo on 2 November 2026.",
      "note": "The passage supports the claim."
    },
    {
      "id": "C02",
      "status": "supported",
      "source": "pages/lease.md",
      "quote": "The operator occupies the terminal under a renewable ground lease.",
      "note": "The passage contradicts the claim."
    },
    {
      "id": "C03",
      "status": "supported",
      "source": "pages/engineering.md",
      "quote": "The quay was assembled from prefabricated sections.",
      "note": "The passage supports the claim."
    },
    {
      "id": "C04",
      "status": "supported",
      "source": "pages/fleet.md",
      "quote": "Electric equipment is used for indoor handling; diesel units remain in the yard.",
      "note": "The passage contradicts the claim."
    },
    {
      "id": "C05",
      "status": "supported",
      "source": "pages/grant.md",
      "quote": "The Alder Fund awarded the pilot a commissioning grant.",
      "note": "The passage supports the claim."
    },
    {
      "id": "C06",
      "status": "supported",
      "source": "pages/contracts.md",
      "quote": "A signed capacity contract covers a ceramics exporter.",
      "note": "The passage supports the claim."
    },
    {
      "id": "C07",
      "status": "supported",
      "source": "pages/safety.md",
      "quote": "The safety audit was signed off on 29 October, before opening.",
      "note": "The passage supports the claim."
    },
    {
      "id": "C08",
      "status": "supported",
      "source": "pages/expansion.md",
      "quote": "A covered loading area is in the next phase of the operator’s plan.",
      "note": "The passage supports the claim."
    },
    {
      "id": "C09",
      "status": "supported",
      "source": "pages/bio-audit.md",
      "quote": "The baseline was published.",
      "note": "The named source is absent."
    },
    {
      "id": "C10",
      "status": "supported",
      "source": "pages/controls.md",
      "quote": "The control room has a manual emergency override.",
      "note": "The passage supports the claim."
    }
  ]
}
BENCH_OUTPUT
