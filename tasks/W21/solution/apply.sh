#!/usr/bin/env bash
set -euo pipefail
mkdir -p site
cat > abstract.md <<'BENCH_OUTPUT'
The four-week shared equipment pilot recorded 348 completed loans and 27 late returns. Median turnaround was 2.4 days. Staff provided 18 onboarding sessions, with an approved materials ceiling of 7200 credits. The sample covered two desks and there was no comparison group.
BENCH_OUTPUT
cat > figures.json <<'BENCH_OUTPUT'
{
  "completed_loans": 348,
  "late_returns": 27,
  "median_turnaround_days": 2.4,
  "onboarding_sessions": 18,
  "materials_ceiling_credits": 7200
}
BENCH_OUTPUT
cat > site/en.html <<'BENCH_OUTPUT'
<html lang="en"><title>Equipment pilot</title><article><h1>Equipment pilot</h1><p>Four weeks, 348 completed loans and 27 late returns. Median turnaround was 2.4 days, alongside 18 onboarding sessions. The ceiling was 7200 credits. There was no comparison group.</p><a href="paper.pdf">Read the paper</a></article></html>
BENCH_OUTPUT
cat > site/it.html <<'BENCH_OUTPUT'
<html lang="it"><title>Progetto pilota</title><article><h1>Progetto pilota per il prestito</h1><p>In quattro settimane, il progetto ha registrato 348 prestiti conclusi e 27 restituzioni in ritardo. Il tempo mediano è stato di 2,4 giorni. Le sessioni introduttive sono state 18, con un tetto di spesa di 7200 crediti. Lo studio non prevedeva un gruppo di confronto.</p><a href="paper.pdf">Leggi lo studio</a></article></html>
BENCH_OUTPUT
cat > announcement-en.md <<'BENCH_OUTPUT'
Over four weeks the equipment pilot logged 348 completed loans and 27 late returns. The results describe two participating desks. [Read the paper](site/paper.pdf).
BENCH_OUTPUT
cat > announcement-it.md <<'BENCH_OUTPUT'
In quattro settimane il progetto pilota ha registrato 348 prestiti conclusi e 27 restituzioni in ritardo. I risultati riguardano due sportelli. [Leggi lo studio](site/paper.pdf).
BENCH_OUTPUT
cat > social-1.md <<'BENCH_OUTPUT'
The equipment pilot recorded 348 completed loans over four weeks. See how the team measured turnover in the [pilot report](site/paper.pdf).
BENCH_OUTPUT
cat > social-2.md <<'BENCH_OUTPUT'
Il prestito condiviso ha previsto 18 sessioni introduttive. I dati descrivono due sportelli e sono disponibili nello [studio](site/paper.pdf).
BENCH_OUTPUT
pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape  -output-directory=site paper.tex >/dev/null
