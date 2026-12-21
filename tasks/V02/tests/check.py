from bench import *

def answer():
    return data("answer.json")

def quote_supports_answer():
    value = answer()
    quote = value["quote"].strip()
    return "Model 04" in quote and "daily default" in quote and quote in text(value["source"])

def valid_source():
    candidate = APP / answer()["source"]
    return candidate.resolve().is_relative_to((APP / "vault").resolve()) and candidate.is_file()

check("core", 35, "Correct daily model", lambda: answer()["model"] == "Model 04")
check("core", 20, "Correct adopted decision and date", lambda: answer()["source"] == "vault/decisions/02.md" and answer()["decision_date"] == "2031-03-19")
check("extra", 15, "Verbatim authority for the selected default", quote_supports_answer)
check("extra", 5, "Citation resolves within the vault", valid_source)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
