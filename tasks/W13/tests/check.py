from bench import *

def continuation():
    return text("continuation.md")

check("core", 15,"Substantive new continuation",lambda: words(continuation()) >= 400 and continuation().strip() not in text("story/current-chapter.md"))
check("extra",15,"Requested word-count range",lambda:650 <= words(continuation()) <= 1000)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
