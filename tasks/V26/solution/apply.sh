#!/bin/bash
set -euo pipefail
cd /app
mkdir -p .
cat > 'piano.json' <<'BENCH_EOF'
[
  {
    "id": "R-14",
    "azione": "confermare sala",
    "quando": "2026-12-21 entro 10:00",
    "dettagli": "Scrivere a Nives, 18 partecipanti"
  },
  {
    "id": "R-17",
    "azione": "esportare CSV",
    "quando": "2026-12-21",
    "dettagli": "Salvare in archivio, non inviare per email"
  },
  {
    "id": "R-21",
    "azione": "preparare bozza",
    "quando": "2026-12-21",
    "dettagli": "Chiedere consegna entro il 23 dicembre, non inviare"
  },
  {
    "id": "R-24",
    "azione": "ordinare foto (facoltativo)",
    "quando": "se avanza tempo; altrimenti 2026-12-22",
    "dettagli": "Per data"
  },
  {
    "id": "R-28",
    "azione": "conservare",
    "quando": "ora",
    "dettagli": "Non cancellare; in revisione"
  },
  {
    "id": "R-31",
    "azione": "attendere",
    "quando": "dopo ricezione giustificativo",
    "dettagli": "Nessun rimborso ora"
  },
  {
    "id": "R-19",
    "azione": "aggiornare presentazione",
    "quando": "2026-12-21 prima delle 15:00",
    "dettagli": "Solo 18 partecipanti, grafica invariata"
  }
]
BENCH_EOF
