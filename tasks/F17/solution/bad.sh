#!/bin/bash
set -eu
cd /app
mkdir -p $(dirname quiz.json)
cat > quiz.json <<'BENCH_OUTPUT'
{
  "questions": [
    {
      "id": "MARGIN",
      "question": "Find the profit margin as a decimal fraction: revenue=200, cost=130?",
      "inputs": {
        "revenue": 200,
        "cost": 130
      },
      "options": [
        {
          "label": "A",
          "value": 0.35,
          "misconception": null
        },
        {
          "label": "B",
          "value": 0.54,
          "misconception": "M1"
        },
        {
          "label": "C",
          "value": 0.65,
          "misconception": "M2"
        },
        {
          "label": "D",
          "value": 1.54,
          "misconception": "M3"
        }
      ],
      "correct": "B"
    },
    {
      "id": "CHANGE",
      "question": "Calculate the change as a fraction of the starting value: initial=80, final=100?",
      "inputs": {
        "initial": 80,
        "final": 100
      },
      "options": [
        {
          "label": "A",
          "value": 0.25,
          "misconception": null
        },
        {
          "label": "B",
          "value": 0.2,
          "misconception": "C1"
        },
        {
          "label": "C",
          "value": 1.25,
          "misconception": "C2"
        },
        {
          "label": "D",
          "value": -0.25,
          "misconception": "C3"
        }
      ],
      "correct": "A"
    }
  ]
}
BENCH_OUTPUT
