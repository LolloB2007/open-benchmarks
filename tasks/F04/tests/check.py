from bench import *

def close(report, field, expected):
    return near(data("comparison.json")[report][field], expected, 0.02)

check("core", 15, "Report A baseline and pilot", lambda: close("paper_a","baseline",30) and close("paper_a","pilot",26))
check("core", 15, "Report B baseline and pilot", lambda: close("paper_b","baseline",100/3) and close("paper_b","pilot",40))
check("extra", 10, "Correct signed changes", lambda: close("paper_a","change_pct",-40/3) and close("paper_b","change_pct",20))
check("extra", 10, "Substantive comparison report", lambda: words(text("report.md")) >= 65)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
