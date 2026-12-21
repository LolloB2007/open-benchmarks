from bench import *

def report():
    return data("comparison.json")

def fields():
    return {row["field"]:(row["before"],row["after"]) for row in report()["changes"]}

check("core", 15, "Substantive comparison of both captures", lambda: set(fields()) == {"sync","open_jobs","priority_filter","refresh"} and bool(report()["issues"]))
check("extra", 10, "Connected to offline", lambda: fields()["sync"] == ("Connected","Offline"))
check("extra", 10, "Open jobs increase", lambda: fields()["open_jobs"] == (7,12))
check("extra", 10, "Priority filter changes", lambda: fields()["priority_filter"] == ("All priorities","Urgent only"))
check("extra", 10, "Last successful refresh time is the same", lambda: fields()["refresh"] == ("09:10","09:10"))

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
