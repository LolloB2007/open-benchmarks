from bench import *

REQUIRED = {
    "approved": {"2031-Autumn": ["P1","Q1"], "2032-Spring": ["P2","Q2"], "2032-Autumn": ["P3","Q3"]},
    "denied": {"2031-Autumn": ["P1","Q0"], "2032-Spring": ["P2"], "2032-Autumn": ["P3","Q1"], "2033-Spring": ["Q2"], "2033-Autumn": ["Q3"]},
}

def normalized(case):
    return {term: sorted(modules) for term, modules in data("answer.json")[case].items()}

def safe_workload():
    return all(1 <= len(modules) <= 2 and len(set(modules)) == len(modules)
               for case in REQUIRED for modules in normalized(case).values())

check("core", 30, "Earliest timetable with Q0 waived", lambda: normalized("approved") == REQUIRED["approved"])
check("core", 30, "Earliest timetable with Q0 required", lambda: normalized("denied") == REQUIRED["denied"])
check("extra", 10, "Terms stay within the shared cap", safe_workload)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
