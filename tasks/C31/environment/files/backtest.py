import csv
import json
from datetime import date, timedelta
from pathlib import Path


def load(path):
    with open(path, newline="") as stream:
        return list(csv.DictReader(stream))


def evaluate(calendar, ticks):
    last = {row["session"]: float(row["price"]) for row in ticks}
    outcomes = []
    gains = []
    for row in calendar:
        if row["state"] != "open":
            continue
        key = row["session"]
        previous = (date.fromisoformat(key) - timedelta(days=1)).isoformat()
        close = last.get(key)
        prior = last.get(previous) if any(
            x["session"] == previous and x["state"] == "open" for x in calendar
        ) else None
        ready = close is not None and prior is not None
        outcomes.append({"date": key, "close": close, "ready": ready})
        if ready and close > prior:
            gains.append(close - prior)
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
