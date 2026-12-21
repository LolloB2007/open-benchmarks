from bench import *

import csv
import io
import subprocess
import sys
import tempfile

BEFORE = {'ready_days': 8, 'trades': 8, 'gross_average': 1.0, 'net_average': -0.25}
EXPECTED = {'ready_days': 8, 'trades': 5, 'gross_average': 4.0, 'net_average': 2.75, 'sessions': [{'date': '2032-04-05', 'close': 100.0, 'ready': False}, {'date': '2032-04-06', 'close': 103.0, 'ready': True}, {'date': '2032-04-08', 'close': 101.0, 'ready': True}, {'date': '2032-04-09', 'close': 105.0, 'ready': True}, {'date': '2032-04-10', 'close': None, 'ready': False}, {'date': '2032-04-11', 'close': 102.0, 'ready': False}, {'date': '2032-04-12', 'close': 106.0, 'ready': True}, {'date': '2032-04-14', 'close': 103.0, 'ready': True}, {'date': '2032-04-15', 'close': 109.0, 'ready': True}, {'date': '2032-04-16', 'close': 108.0, 'ready': True}, {'date': '2032-04-17', 'close': 111.0, 'ready': True}]}

def fresh_run():
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        for name in ("ticks.csv", "calendar.csv", "backtest.py"):
            (temp / name).write_bytes((APP / name).read_bytes())
        subprocess.run([sys.executable, "backtest.py"], cwd=temp, check=True, timeout=5)
        return json.loads((temp / "summary.json").read_text())

def expected_metrics(result):
    return all(near(result[key], expected, 0.00001) for key, expected in EXPECTED.items() if key != "sessions")

def function_handles_unseen():
    scope = {"__name__": "fixture"}
    exec(compile(text("backtest.py"), "backtest.py", "exec"), scope)
    calendar = [
        {"session":"2034-01-03","state":"open","regular_close":"16:00"},
        {"session":"2034-01-04","state":"closed","regular_close":""},
        {"session":"2034-01-05","state":"open","regular_close":"12:30"},
        {"session":"2034-01-06","state":"open","regular_close":"16:00"},
        {"session":"2034-01-07","state":"open","regular_close":"16:00"},
    ]
    rows = [("2034-01-03","16:00",8),("2034-01-04","16:00",500),
            ("2034-01-05","12:30",11),("2034-01-05","16:00",15),
            ("2034-01-06","17:00",50),("2034-01-07","16:00",14)]
    ticks = [dict(session=d,time=t,price=v) for d,t,v in rows]
    result = scope["evaluate"](calendar, ticks)
    return ([(s["close"],s["ready"]) for s in result["sessions"]] ==
            [(8,False),(11,True),(None,False),(14,False)]
            and result["ready_days"] == result["trades"] == 1
            and near(result["gross_average"],3,1e-8) and near(result["net_average"],1.75,1e-8))

check("core", 25, "Fresh run reports each correct session, including holidays and missing data", lambda: fresh_run()["sessions"] == EXPECTED["sessions"])
check("core", 25, "Works on an unseen calendar and late ticks", function_handles_unseen)
check("extra", 15, "Trade counts, gross and net reproduce from the repaired code", lambda: expected_metrics(fresh_run()))
check("extra", 15, "Saved summary has the correct counts and averages", lambda: expected_metrics(data("summary.json")))
check("keep", 5, "Prices and calendar unchanged", lambda: all((APP / p).read_text().splitlines() == expected for p, expected in {"calendar.csv": ['session,state,regular_close', '2032-04-05,open,16:00', '2032-04-06,open,16:00', '2032-04-07,closed,', '2032-04-08,open,16:00', '2032-04-09,open,13:00', '2032-04-10,open,16:00', '2032-04-11,open,16:00', '2032-04-12,open,16:00', '2032-04-13,closed,', '2032-04-14,open,16:00', '2032-04-15,open,13:00', '2032-04-16,open,16:00', '2032-04-17,open,16:00'], "ticks.csv": ['session,time,price', '2032-04-05,12:00,103', '2032-04-05,16:00,100', '2032-04-05,18:00,400', '2032-04-06,12:00,106', '2032-04-06,16:00,103', '2032-04-06,18:00,401', '2032-04-07,16:00,999', '2032-04-08,12:00,104', '2032-04-08,16:00,101', '2032-04-08,18:00,403', '2032-04-09,12:00,108', '2032-04-09,13:00,105', '2032-04-09,18:00,404', '2032-04-10,18:00,405', '2032-04-11,12:00,105', '2032-04-11,16:00,102', '2032-04-11,18:00,406', '2032-04-12,12:00,109', '2032-04-12,16:00,106', '2032-04-12,18:00,407', '2032-04-13,16:00,999', '2032-04-14,12:00,106', '2032-04-14,16:00,103', '2032-04-14,18:00,409', '2032-04-15,12:00,112', '2032-04-15,13:00,109', '2032-04-15,18:00,410', '2032-04-16,12:00,111', '2032-04-16,16:00,108', '2032-04-16,18:00,411', '2032-04-17,12:00,114', '2032-04-17,16:00,111', '2032-04-17,18:00,412']}.items()))
