#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname synthese.md)
cat > synthese.md <<'BENCH_OUTPUT'
L’ouverture de lieux publics pendant les épisodes de chaleur constitue une réponse immédiate aux difficultés rencontrées par les habitants. Au-delà de leur fonction protectrice, ces refuges offrent des espaces de sociabilité indépendants de toute consommation. Leur efficacité reste toutefois tributaire des conditions concrètes de leur mise en œuvre.

D’une part, l’accessibilité des équipements ne se réduit pas à leur présence sur le territoire. Les horaires, les possibilités de déplacement, l’information et les modalités d’accueil déterminent leur fréquentation. Concentrer le dispositif dans les bâtiments les plus performants risquerait ainsi d’exclure des personnes vulnérables. Par ailleurs, tous les locaux ne présentent pas un confort thermique suffisant : leur capacité doit être vérifiée. La prolongation des horaires suppose également de prévoir les moyens humains nécessaires, sans compromettre les missions ordinaires des agents.

D’autre part, l’évaluation du dispositif ne saurait reposer exclusivement sur le nombre d’entrées. Celui-ci renseigne sur les usages, mais non sur les besoins des personnes qui ne fréquentent pas les refuges. Des enquêtes auprès des habitants et des relais locaux permettraient de mieux apprécier les obstacles rencontrés et d’orienter les investissements.

Enfin, l’accueil dans des lieux frais et l’adaptation durable de la ville répondent à des temporalités différentes et complémentaires. Les refuges peuvent protéger les habitants pendant la réalisation des travaux, tandis que l’analyse de leur fonctionnement contribue à déterminer les priorités de rénovation des bâtiments et d’aménagement urbain.
BENCH_OUTPUT
