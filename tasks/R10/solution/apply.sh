#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "concepts": [
    {
      "title": "Object biography",
      "mechanism": "Visitors map one object's life through story cards and small-group interviews, then assemble a collective timeline.",
      "audience": "Personal stories make the theme accessible without expertise.",
      "feasibility": "Cards and tables; one facilitator and three group hosts."
    },
    {
      "title": "Repair detective",
      "mechanism": "Teams inspect safe broken textiles and inert objects, matching symptoms to possible reversible fixes using clue stations.",
      "audience": "Hands-on puzzle for teens and adults.",
      "feasibility": "Four supervised stations with blunt tools; no electronics."
    },
    {
      "title": "Repair-or-replace council",
      "mechanism": "A mock town council debates fictional household cases with evidence cards, votes and compares tradeoffs.",
      "audience": "Social, accessible decision exercise.",
      "feasibility": "Projector, paper ballots, four roles for volunteers."
    },
    {
      "title": "The quiet mending bar",
      "mechanism": "Participants choose a small scrap-textile stitch or patch demonstration and leave with a sample and instructions.",
      "audience": "Low-pressure practical learning for quiet visitors.",
      "feasibility": "Two demonstration tables and two roaming volunteers."
    },
    {
      "title": "Museum of failed fixes",
      "mechanism": "Curate a mini exhibition from fictional failed repairs, write alternative labels, and walk through a gallery with peer discussion.",
      "audience": "Visual storytelling for nontechnical visitors.",
      "feasibility": "Tables, printed photos, cards; no live repair."
    }
  ]
}
BENCH_OUTPUT
