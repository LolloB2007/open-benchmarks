#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname answer.json)
cat > answer.json <<'BENCH_OUTPUT'
{
  "poster": {
    "title": "Riparare insieme",
    "date": "2026-11-21",
    "start": "14:30",
    "end": "17:15",
    "location": "Sala Rovere, Centro Lireno",
    "seats": 36,
    "registration_deadline": "2026-11-18",
    "email": "laboratorio@lireno.example",
    "price_eur": 0
  },
  "note": {
    "form": "CL-82",
    "delivery_date": "2026-11-19",
    "responsible": "Mara Vellin",
    "material": "12 kit di minuteria",
    "storage": "Armadio 4, piano terra",
    "pickup_date": "2026-11-23",
    "pickup_time": "09:15",
    "deposit_eur": 48
  }
}
BENCH_OUTPUT
