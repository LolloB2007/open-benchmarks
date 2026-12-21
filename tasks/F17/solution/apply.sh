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
      "correct": "A"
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
    },
    {
      "id": "COMPOUND",
      "question": "Find the final compounded balance: principal=1000, rate=0.1, periods=3?",
      "inputs": {
        "principal": 1000,
        "rate": 0.1,
        "periods": 3
      },
      "options": [
        {
          "label": "A",
          "value": 1331.0,
          "misconception": null
        },
        {
          "label": "B",
          "value": 1300.0,
          "misconception": "G1"
        },
        {
          "label": "C",
          "value": 1100.0,
          "misconception": "G2"
        },
        {
          "label": "D",
          "value": 331.0,
          "misconception": "G3"
        }
      ],
      "correct": "A"
    },
    {
      "id": "PV",
      "question": "Find the present value: future=1210, rate=0.1, periods=2?",
      "inputs": {
        "future": 1210,
        "rate": 0.1,
        "periods": 2
      },
      "options": [
        {
          "label": "A",
          "value": 1000.0,
          "misconception": null
        },
        {
          "label": "B",
          "value": 1464.1,
          "misconception": "P1"
        },
        {
          "label": "C",
          "value": 1100.0,
          "misconception": "P2"
        },
        {
          "label": "D",
          "value": 1008.33,
          "misconception": "P3"
        }
      ],
      "correct": "A"
    },
    {
      "id": "WEIGHT",
      "question": "Find the weighted mean: a=20, b=60, wa=1, wb=3?",
      "inputs": {
        "a": 20,
        "b": 60,
        "wa": 1,
        "wb": 3
      },
      "options": [
        {
          "label": "A",
          "value": 50.0,
          "misconception": null
        },
        {
          "label": "B",
          "value": 40.0,
          "misconception": "W1"
        },
        {
          "label": "C",
          "value": 200,
          "misconception": "W2"
        },
        {
          "label": "D",
          "value": 30.0,
          "misconception": "W3"
        }
      ],
      "correct": "A"
    }
  ]
}
BENCH_OUTPUT
