from bench import *

REQUIRED = {"retry": "components/slots.md", "local-time": "components/reports.md", "empty": "components/offline.md"}

def gaps():
    return data("answer.json")["gaps"]

def retained():
    return set(data("answer.json")["retain"])

check("core", 25, "All genuine gaps without duplicate or superseded work", lambda: sorted(row["id"] for row in gaps()) == sorted(REQUIRED))
check("extra", 20, "The three gaps cite their implementation notes", lambda: {row["id"]: row["source"] for row in gaps()} == REQUIRED)
check("extra", 25, "Retains the approved components", lambda: retained() == {"intake form", "slot ledger", "weekly export command", "audit log"})

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
