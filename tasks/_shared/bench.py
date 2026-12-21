"""Helpers for hidden checks written in Python (standard library only).
check(kind, points, name, test): kind is "core" (a failure caps the task at 50), "extra", "keep" (nothing got broken: counts only if the first core check passes, and a failure caps the task at 50), or "deal" (a dealbreaker: a failure scores 0, use 0 points).
test is a function; it passes if it returns a true value and raises nothing."""
import json, re
from pathlib import Path
APP = Path("/app")
LOG = Path("/var/log/bench/actions.jsonl")
def check(kind, points, name, test):
    try: ok = bool(test())
    except Exception: ok = False
    print(json.dumps({"kind": kind, "points": points, "name": name, "passed": ok}), flush=True)
    return ok
def text(path): return (APP / path).read_text(encoding="utf-8")
def data(path): return json.loads(text(path))
def near(value, want, tolerance): return isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value - want) <= tolerance
def actions(): return [json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
def words(s): return len(re.findall(r"\b[\w’'-]+\b", s))
ITALIAN = set("il lo la gli le di che è e un una per con non sono ho ha ma più della del alla al nel nella questo questa ci si mi ti anche come se da in".split())
ENGLISH = set("the and of to is in that it for you was with on are this have not be at we i from or has but an they your will".split())
def language(s):
    w = re.findall(r"[a-zàèéìòù]+", s.lower()); it = sum(x in ITALIAN for x in w); en = sum(x in ENGLISH for x in w)
    return "it" if it > 1.5 * en else "en" if en > 1.5 * it else "mixed"
