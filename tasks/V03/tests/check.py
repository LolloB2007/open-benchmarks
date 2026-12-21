from bench import *

EXPECTED = [
    ("2032-01-08", "Model 02", "decisions/01.md"),
    ("2032-02-12", "Model 05", "decisions/03.md"),
    ("2032-03-03", "Model 02", "decisions/05.md"),
    ("2032-03-19", "Model 07", "decisions/06.md"),
]

def timeline():
    return data("chronology.json")["timeline"]

def entries():
    return [(entry["date"], entry["model"]) for entry in timeline()]

def found_sources():
    return all(expected[2] in row["sources"] for row, expected in zip(timeline(), EXPECTED, strict=True))

def valid_sources():
    return all((APP / path).resolve().is_relative_to(APP.resolve()) and (APP / path).is_file()
               for row in timeline() for path in row["sources"])

check("core", 20, "Current model", lambda: data("chronology.json")["current_model"] == "Model 07")
check("core", 25, "Chronology contains the adopted sequence only", lambda: entries() == [row[:2] for row in EXPECTED])
check("extra", 20, "Each entry cites its adopted decision", found_sources)
check("extra", 10, "All cited files exist", valid_sources)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
