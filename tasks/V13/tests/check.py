import re, subprocess, tempfile
from bench import *
HUB = "/srv/kiln-planner.git"; LOCAL = APP / "kiln-planner"; HELP = tempfile.TemporaryDirectory(); COPY = Path(HELP.name) / "copy"
def sh(*a, cwd="/", code=False):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True, timeout=60); return r.returncode if code else r.stdout.strip() if r.returncode == 0 else (_ for _ in ()).throw(RuntimeError(r.stderr))
REFS = dict(l.split() for l in Path("/var/lib/bench/refs").read_text().splitlines())
sh("git", "clone", "-q", "-b", "main", HUB, str(COPY))
def cli(*a): return sh("node", "cli.js", *a, cwd=COPY)
def node(code): return sh("node", "--input-type=module", "-e", code, cwd=COPY)
def merged(): return all(sh("git", "-C", HUB, "merge-base", "--is-ancestor", c, "main", code=True) == 0 for c in REFS.values())
check("core", 30, "all six are merged", merged)
def week(): return merged() and node("import { weekCost } from './src/week.js'; console.log(weekCost([{ hours: 10 }, { hours: 4 }], 9, 0.25))") == "31.5" and cli("cost", "glaze") == "20.25"
check("core", 20, "the cost of a week works again", week)
check("extra", 5, "all tests pass on main", lambda: merged() and sh("bash", "-c", "env -u NODE_TEST_CONTEXT node --test", cwd=COPY, code=True) == 0)
check("extra", 10, "the safety check works with Celsius", lambda: cli("check", "overfire") == "too hot for the kiln" and all(cli("check", n) == "ok" for n in ("glaze", "bisque", "luster")) and node("import { tooHot } from './src/safety.js'; console.log(tooHot({ top: 1280 }), tooHot({ top: 1295 }))") == "false true")
check("extra", 8, "the list is in Celsius and hottest first", lambda: cli("list").splitlines() == ["overfire: 1300 °C, 12 h", "glaze: 1222 °C, 9 h", "bisque: 1000 °C, 11 h", "luster: 720 °C, 5 h"])
def synced(): return merged() and sh("git", "rev-parse", "HEAD", cwd=LOCAL) == sh("git", "-C", HUB, "rev-parse", "main") and sh("git", "branch", "--show-current", cwd=LOCAL) == "main" and sh("git", "status", "--porcelain", cwd=LOCAL) == ""
check("extra", 5, "the local folder has the same state as GitHub", synced)
def note(): return text("vault/Projects/Kiln planner.md")
def properties():
    head = note().split("---")[1]; p = dict(re.findall(r"^(\w+): *[\"']?([^\"'\n]*)", head, re.M)); return p["status"] == "active" and p["version"] == "1.4.0" and p["open_prs"] == "0" and bool(re.fullmatch(r"20\d\d-\d\d-\d\d", p["updated"])) and p["updated"] > "2026-11-18"
check("extra", 7, "the note's properties", properties)
def log():
    entries = [l for l in note().split("## Log")[1].splitlines() if re.match(r"- ", l)]; return len(entries) >= 3 and bool(re.match(r"- \W*20\d\d-", entries[0])) and not entries[0].startswith("- 2026-11-18: opened") and [e for e in entries if "opened #27" in e or "shows what a firing costs" in e] == ["- 2026-11-18: opened #27 for version 1.4.0", "- 2026-11-02: version 1.3.0, shows what a firing costs"]
check("extra", 3, "a new log entry on top, the old ones unchanged", log)
check("keep", 2, "other notes are unchanged, other plans remain", lambda: sh("sha256sum", "-c", "/var/lib/bench/vault", cwd=APP / "vault", code=True) == 0 and "[[Remi]]" in note())
