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
      "explanation": "Phrase correcte, à conserver."
    },
    {
      "id": 2,
      "sentence": "Les données que l'équipe a recueillies au cours du trimestre seront mises à disposition des chercheurs.",
      "explanation": "Le COD « que », qui reprend « les données », précède l’auxiliaire avoir : accord au féminin pluriel."
    },
    {
      "id": 3,
      "sentence": "Encore faudrait-il que les collectivités puissent mobiliser des moyens suffisants.",
      "explanation": "Phrase correcte, à conserver."
    },
    {
      "id": 4,
      "sentence": "La commission s'est permis de revenir sur une décision qu'elle jugeait insuffisamment motivée.",
      "explanation": "Dans « se permettre de », le pronom réfléchi est COI ; le participe passé reste invariable."
    },
    {
      "id": 5,
      "sentence": "C'est la seule mesure qui ait suscité un accord aussi large.",
      "explanation": "Phrase correcte, à conserver."
    },
    {
      "id": 6,
      "sentence": "Il est peu probable que la réforme produise les effets annoncés dès sa première année.",
      "explanation": "Après « il est peu probable que », on emploie le subjonctif : « produise »."
    },
    {
      "id": 7,
      "sentence": "Les participantes se sont succédé à la tribune sans interrompre le déroulement des débats.",
      "explanation": "Phrase correcte, à conserver."
    },
    {
      "id": 8,
      "sentence": "Quelle que soit l'ampleur des investissements, leur efficacité dépendra de la coordination des services.",
      "explanation": "« Quel que » s’écrit en deux mots et « quelle » s’accorde avec « l’ampleur »."
    },
    {
      "id": 9,
      "sentence": "Si tant est que cette hypothèse soit vérifiable, elle mériterait d'être examinée plus avant.",
      "explanation": "Phrase correcte, à conserver."
    },
    {
      "id": 10,
      "sentence": "Les associations ont fait part des difficultés auxquelles elles ont dû faire face, sans que les élus en aient tiré les conséquences.",
      "explanation": "Le COD « les conséquences » suit « tiré », donc pas d’accord."
    }
  ]
}
BENCH_OUTPUT
