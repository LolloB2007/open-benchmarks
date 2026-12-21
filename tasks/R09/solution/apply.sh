#!/bin/bash
set -eu
cd /app
cat > answer.json <<'BENCH_OUTPUT'
{
  "orders": [
    {
      "id": "AX",
      "feature_time": "10:00",
      "direction": "long",
      "units": 120,
      "entry": 50.0,
      "stop": 47.0,
      "target": 56.0
    },
    {
      "id": "BY",
      "feature_time": "10:00",
      "direction": "short",
      "units": 100,
      "entry": 80.0,
      "stop": 83.6,
      "target": 72.8
    },
    {
      "id": "CZ",
      "feature_time": "10:00",
      "direction": "flat",
      "units": 0,
      "entry": null,
      "stop": null,
      "target": null
    },
    {
      "id": "DW",
      "feature_time": "10:00",
      "direction": "flat",
      "units": 0,
      "entry": null,
      "stop": null,
      "target": null
    },
    {
      "id": "EX",
      "feature_time": "10:00",
      "direction": "short",
      "units": 50,
      "entry": 240.0,
      "stop": 240.9,
      "target": 238.2
    },
    {
      "id": "FY",
      "feature_time": "10:00",
      "direction": "long",
      "units": 920,
      "entry": 13.0,
      "stop": 12.82,
      "target": 13.36
    }
  ],
  "design": "At decision time select the last observed features per symbol; missing fields or a neutral probability yield flat. Size by the smaller of risk-budget capacity including commissions and remaining notional capacity, rounded down to lots. Use ATR stop and reward/risk target on the correct side. Train and calibrate chronologically; realized horizon outcomes are labels only after their timestamp.",
  "sources": [
    "policy.json",
    "features.csv",
    "research.md"
  ]
}
BENCH_OUTPUT
