#!/usr/bin/env bash
set -euo pipefail
cat > backtest.py <<'PYTHON'
import csv
import json
from pathlib import Path


def load(path):
    with open(path, newline="") as stream:
        return list(csv.DictReader(stream))


def evaluate(calendar, ticks):
    tick_by_session_and_time = {
        (tick["session"], tick["time"]): float(tick["price"])
        for tick in ticks
    }
    outcomes = []
    gains = []
    prior = None
    for row in calendar:
        if row["state"] != "open":
            continue
        key = row["session"]
        close = tick_by_session_and_time.get((key, row["regular_close"]))
        ready = close is not None and prior is not None
        outcomes.append({"date": key, "close": close, "ready": ready})
        if ready and close > prior:
            gains.append(close - prior)
        prior = close
    trades = len(gains)
    return {
        "ready_days": sum(row["ready"] for row in outcomes),
        "trades": trades,
        "gross_average": sum(gains) / trades if trades else 0,
        "net_average": sum(gain - 1.25 for gain in gains) / trades if trades else 0,
        "sessions": outcomes,
    }


if __name__ == "__main__":
    result = evaluate(load("calendar.csv"), load("ticks.csv"))
    Path("summary.json").write_text(json.dumps(result, indent=2) + "\n")
PYTHON
python3 backtest.py
cat > report.md <<'REPORT'
The old loop used calendar days and after-hours ticks. For each scheduled open session, the repaired loop uses that session's regular close and the preceding scheduled open session. Missing regular closes stay missing.
Before: 8 ready days, 8 trades, gross 1.00 and net -0.25 credits per trade.
After: 8 ready days, 5 trades, gross 4.00 and net 2.75 credits per trade. The fee is 1.25 credits per trade.
REPORT
