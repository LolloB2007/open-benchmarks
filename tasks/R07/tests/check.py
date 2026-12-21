from bench import *

EXPECTED = {
    "C1": "constraints/budget.md", "C2": "constraints/schedule.md",
    "C3": "constraints/transport.md", "C4": "constraints/training.md",
    "C5": "constraints/availability.md", "C6": "constraints/evidence.md",
}

def decision():
    return data("decision.json")

def constraints():
    rows = decision()["constraints"]
    return {row["id"]: row["source"] for row in rows if str(row["fact"]).strip()}

check("core", 20, "Decision and substantive reasoning delivered", lambda: decision()["decision"] in {"A","B","conditional"} and words(decision()["reasoning"]) >= 45)
check("core", 25, "All six current constraints grounded in source records", lambda: constraints() == EXPECTED)
check("extra", 15, "Both offers cited", lambda: set(decision()["offer_sources"]) == {"offers/A.md","offers/B.md"})

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
