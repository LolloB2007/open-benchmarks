#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "stages": [
    {
      "id": "E1",
      "cash": 650,
      "loans": 2040,
      "deposits": 2240,
      "other_liabilities": 150,
      "equity": 300,
      "total_assets": 2690,
      "total_liabilities_equity": 2690
    },
    {
      "id": "E2",
      "cash": 410,
      "loans": 2040,
      "deposits": 2240,
      "other_liabilities": 150,
      "equity": 300,
      "total_assets": 2690,
      "total_liabilities_equity": 2690
    },
    {
      "id": "E3",
      "cash": 560,
      "loans": 2040,
      "deposits": 2150,
      "other_liabilities": 150,
      "equity": 300,
      "total_assets": 2600,
      "total_liabilities_equity": 2600
    },
    {
      "id": "E4",
      "cash": 560,
      "loans": 2000,
      "deposits": 2110,
      "other_liabilities": 150,
      "equity": 300,
      "total_assets": 2560,
      "total_liabilities_equity": 2560
    },
    {
      "id": "E5",
      "cash": 766,
      "loans": 1800,
      "deposits": 2110,
      "other_liabilities": 150,
      "equity": 306,
      "total_assets": 2566,
      "total_liabilities_equity": 2566
    }
  ]
}
BENCH_OUTPUT
