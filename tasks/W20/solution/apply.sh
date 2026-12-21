#!/usr/bin/env bash
set -euo pipefail
cat > carousel.tex <<'TEX'
\documentclass[11pt]{article}
\input{portrait-layout.tex}
\begin{document}
\panelheading{A three-week repair pilot}
A trial in September 2035 evaluated whether neighbourhood desks could handle more repairs using their existing intake definition.
\newpage
\panelheading{What the pilot measured}
Completed repairs were counted once per ticket. Return visits did not add to the total.
Training time and missing durations were kept outside the analysis.
\newpage
\panelheading{Completed repairs rose}
The three weeks recorded 42, 57 and 63 completed repairs.

\includegraphics[width=\linewidth]{completions.png}

Source: pilot desk ledger, September 2035.
\newpage
\panelheading{Material allocation by site}
Site 01 received 180 credits, Site 02 received 240, and Site 03 received 300.

\includegraphics[width=\linewidth]{materials.png}

Source: pilot allocation schedule, September 2035.
\newpage
\panelheading{The pilot had a fixed ceiling}
The approved ceiling was 780 credits. Total material allocation was 720 credits.
The review point was 15 October 2035.
\newpage
\panelheading{What the figures cannot establish}
There was no comparison site. The three-week trend and the allocation figures do not establish cause and effect.
\newpage
\panelheading{Read the full notes}
Use \texttt{paper.md} for the methods and definitions.
Check the next monthly ledger before extending the operating period.
\end{document}
TEX
pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape carousel.tex >/dev/null
