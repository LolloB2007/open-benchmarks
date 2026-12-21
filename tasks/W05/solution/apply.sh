#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname email.md)
cat > email.md <<'BENCH_OUTPUT'
Oggetto: Ricevimento per il progetto di Sociologia urbana

Gentile Professoressa Coren,

Le scrivo per riprendere la mia mail del 9 dicembre relativa al ricevimento per il progetto di Sociologia urbana. In vista della consegna del 22 dicembre, vorrei confrontarmi brevemente con Lei sulla delimitazione del campione di interviste. Se avesse disponibilità, potrei passare il 21 dopo le 14 oppure il 22 prima delle 10.

La ringrazio per il tempo e resto a disposizione.

Cordiali saluti,
Elia Neri
BENCH_OUTPUT
