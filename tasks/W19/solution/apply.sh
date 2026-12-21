#!/usr/bin/env bash
set -euo pipefail
cat > note.tex <<'TEX'
\documentclass[11pt,a4paper]{article}
\input{note-layout.tex}
\begin{document}
\briefheading{Repair pilot research note}

\textbf{Observation window.} Three consecutive weeks in September 2035.
All sites used the same intake definition.

\textbf{Completion counts.} The teams completed 42, 57, and 63 repairs. Tickets
with a return visit were counted once. This measures completions rather than
repeat demand.

\begin{center}
\begin{tabular}{lrr}
\toprule
Site & Material allocation (credits) & Open tickets \\
\midrule
Site 01 & 180 & 5 \\
Site 02 & 240 & 7 \\
Site 03 & 300 & 8 \\
\bottomrule
\end{tabular}
\end{center}

\begin{center}
\includegraphics[width=.47\linewidth]{completions.png}\hfill
\includegraphics[width=.47\linewidth]{materials.png}
\end{center}

\textbf{Notes.} Training time was excluded. Missing times were not imputed.
These observations cannot establish a causal effect. Reconcile open tickets
against the next monthly ledger before extending the pilot.
\end{document}
TEX
pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape note.tex >/dev/null
