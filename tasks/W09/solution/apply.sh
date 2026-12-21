#!/usr/bin/env bash
set -euo pipefail
cat > annuncio.md <<'BENCH_OUTPUT'
# Laboratorio di riparazione

Il 17 maggio 2032 porta un piccolo oggetto guasto nella sala pubblica. Il laboratorio si svolge dalle 14:30 alle 17:00 ed è gratuito per chi ha almeno 14 anni. Prenota online. Nella conferma trovi le indicazioni per arrivare. Mostrala all’ingresso. Troverai attrezzi e ricambi sul posto.
BENCH_OUTPUT
cat > ui-it.json <<'BENCH_OUTPUT'
{
  "book": "Prenota un posto",
  "cancel": "Annulla prenotazione",
  "seats": "{count} posti disponibili",
  "details": "Dettagli del laboratorio",
  "waitlist": "Entra in lista d’attesa"
}
BENCH_OUTPUT
