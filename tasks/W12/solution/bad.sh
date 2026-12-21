#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname corrections.json)
cat > corrections.json <<'BENCH_OUTPUT'
{
  "corrections": [
    {
      "id": 1,
      "sentence": "Quoique les résultats soient encourageants, il serait prématuré d'en tirer une conclusion définitive.",
      "explanation": "Rien à signaler."
    },
    {
      "id": 2,
      "sentence": "Les données que l'équipe a recueilli au cours du trimestre seront mises à disposition des chercheurs.",
      "explanation": "Rien à signaler."
    },
    {
      "id": 3,
      "sentence": "Encore faudrait-il que les collectivités puissent mobiliser des moyens suffisants.",
      "explanation": "Rien à signaler."
    },
    {
      "id": 4,
      "sentence": "La commission s'est permise de revenir sur une décision qu'elle jugeait insuffisamment motivée.",
      "explanation": "Rien à signaler."
    }
  ]
}
BENCH_OUTPUT
