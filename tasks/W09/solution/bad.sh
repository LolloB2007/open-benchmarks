#!/usr/bin/env bash
set -euo pipefail
cat > annuncio.md <<'BENCH_OUTPUT'
Prenota questo laboratorio. Si svolgerà il 18 maggio dalle 14:00 e sarà a pagamento.
BENCH_OUTPUT
cat > ui-it.json <<'BENCH_OUTPUT'
{
  "book": "Prenota un posto"
}
BENCH_OUTPUT
