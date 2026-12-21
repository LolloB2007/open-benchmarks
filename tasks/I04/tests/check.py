from bench import *
# The request doesn't say where to save it, so next to the images counts too.
import os
def got(): return {int(re.sub(r"\D", "", str(x))) for x in data(next((p for p in ("findings.json", "paper/findings.json") if (APP / p).exists()), "findings.json"))["contradictions"]}
check("core", 15, "at least two of the three contradictions found", lambda: len(got() & {2, 5, 7}) >= 2)
for n in (2, 5, 7): check("extra", 15, f"P{n} found", lambda: n in got())
check("keep", 15, "no false alarms", lambda: not got() - {2, 5, 7})
