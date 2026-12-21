from bench import *

def rows():
    entries = data("answer.json")["roles"]
    result = {entry["id"]: entry for entry in entries}
    if len(result) != len(entries):
        raise ValueError("duplicate IDs")
    return result

def confirmed():
    return {key for key, entry in rows().items() if entry["eligibility"] == "confirmed"}

def cited():
    return all("listings/" + key + ".md" in entry["sources"] for key, entry in rows().items())

def local_citations():
    return all((APP / source).resolve().is_relative_to(APP.resolve()) and (APP / source).is_file()
               for entry in rows().values() for source in entry["sources"])

check("core", 30, "Exact shortlist of confirmed roles", lambda: confirmed() == {"A01","A03","A09"})
check("core", 20, "The only unresolved role is separate", lambda: set(rows()) == {"A01","A03","A05","A09"} and rows()["A05"]["eligibility"] == "unclear")
check("extra", 20, "All selections cite the saved listings", cited)
check("extra", 15, "Correct regional authority for office-specific cases", lambda: all("policy/region-1.md" in rows()[key]["sources"] for key in ("A03","A09")))
check("extra", 10, "All citations point to local records", local_citations)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
