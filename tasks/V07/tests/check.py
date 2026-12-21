from bench import *

PATTERNS = {'REQ-01': ['07:40'], 'REQ-02': ['12', 'replenish'], 'REQ-03': ['3', '1', '2'], 'REQ-04': ['18', 'minute'], 'REQ-05': ['same', 'receipt id'], 'REQ-06': ['thursday', '15:10'], 'REQ-07': ['9', 'week', 'csv'], 'REQ-08': ['2', 'sample'], 'REQ-09': ['index', 'intake', 'count'], 'REQ-10': ['hold.queue'], 'REQ-11': ['read-only', 'sync'], 'REQ-12': ['queue_id']}
def output():
    return text("compact.md")

def includes(key):
    lines = [line.casefold() for line in output().splitlines() if key in line]
    if len(lines) != 1:
        return False
    return all(term in lines[0].split(key.casefold(), 1)[-1] for term in PATTERNS[key])

def active_only():
    return not any(value in output().casefold() for value in ("08:20","30 minutes","12 weeks","6 samples","second receipt id"))

check("core", 15, "Substantially shortened runbook", lambda: 60 <= words(output()) <= words(text("runbook.md"))/3)
check("core", 20, "Every linked closeout and recovery rule retained", lambda: all(includes(k) for k in ("REQ-09","REQ-10","REQ-11","REQ-12")))
check("extra", 20, "All prerequisite, opening, stocking and queue rules retained", lambda: all(includes(k) for k in ("REQ-01","REQ-02","REQ-03","REQ-04")))
check("extra", 15, "Retry, reporting, storage and restore instructions retained", lambda: all(includes(k) for k in ("REQ-05","REQ-06","REQ-07","REQ-08")))
check("extra", 10, "Obsolete historical values dropped", active_only)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
