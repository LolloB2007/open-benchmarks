from bench import *

EXPECTED = {'q1': {'answer': '6–27 September', 'pages': [6]}, 'q2': {'answer': 142, 'pages': [13]}, 'q3': {'answer': 15.5, 'pages': [16, 17]}, 'q4': {'answer': 'Site 03', 'pages': [34, 38]}, 'q5': {'answer': 7400, 'pages': [19]}, 'q6': {'answer': 907, 'pages': [25]}, 'q7': {'answer': 21, 'pages': [31]}, 'q8': {'answer': {'site': 'Site 03', 'month': 'December', 'evening_sessions_per_month': 3}, 'pages': [39]}}
def equal(key):
    actual = data("answer.json")[key]["answer"]
    expected = EXPECTED[key]["answer"]
    if key == "q1":
        return re.sub(r"\s+", "", actual.casefold().replace("–","-").replace(" to ","-")) == "6-27september"
    return actual == expected and not isinstance(actual, bool)

def supports(key):
    pages = data("answer.json")[key]["pages"]
    return sorted(set(pages)) == EXPECTED[key]["pages"]

check("core", 15, "A majority of answers are correct", lambda: sum(equal(q) for q in EXPECTED) >= 5)
check("extra", 20, "Published window, loan count and shift conversion", lambda: all(equal(q) for q in ("q1","q2","q3")))
check("extra", 20, "Site eligibility and final implementation", lambda: all(equal(q) for q in ("q4","q8")))
check("extra", 20, "Approved ceiling, final cohort and unit price", lambda: all(equal(q) for q in ("q5","q6","q7")))
check("extra", 20, "Complete page evidence for each finding", lambda: all(supports(q) for q in EXPECTED))

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
