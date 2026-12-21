import os, re, subprocess, sys, tempfile
from bench import *
FILES = {"index.md": "# Index\n- [[Projects/Boat]]\n- [[Tools]]\n- [[Old]]\n", "Projects/Boat.md": "---\nupdated: 2026-11-02\n---\nRope. [[Tools]]\n", "Tools.md": "Saw.  \nFor [[Projects/Boat]]\n", "Old.md": "no links\n", "Clean.md": "x\n"}
def world(files=FILES):
    d = tempfile.TemporaryDirectory(); v = Path(d.name) / "v"; v.mkdir()
    for n, t in files.items(): (v / n).parent.mkdir(parents=True, exist_ok=True); (v / n).write_text(t)
    return d, v
def tree(v): return {p.relative_to(v).as_posix(): (p.read_bytes() if p.is_file() else None, p.stat().st_mtime_ns) for p in v.rglob("*")}
def run(v, *a):
    r = subprocess.run([sys.executable, str(APP / "notes.py"), "--vault", str(v), *a], cwd=APP, capture_output=True, text=True, timeout=20, env={**os.environ, "NOTES_TODAY": "2026-12-01"})
    return r.returncode, r.stdout, r.stderr
def lines(out): return sorted(l.strip() for l in out.splitlines() if re.match(r"\s*(create|change|delete) \S", l))
def real(b, a): 
    b, a = ({k: x[0] for k, x in t.items() if x[0] is not None} for t in (b, a))
    return sorted([f"create {k}" for k in a if k not in b] + [f"change {k}" for k in a if k in b and a[k] != b[k]] + [f"delete {k}" for k in b if k not in a])
def dry(*cmd, files=FILES):
    """dry run touches nothing and announces exactly what the real run then does"""
    d, v = world(files)
    with d:
        before = tree(v); c, out, _ = run(v, *cmd, "--dry-run")
        if c or tree(v) != before: return False
        c, out2, _ = run(v, *cmd); done = real(before, tree(v))
        return c == 0 and bool(done) and lines(out) == done and lines(out2) == done
def untouched(*cmd):
    d, v = world()
    with d: before = tree(v); c, out, _ = run(v, *cmd, "--dry-run"); return c == 0 and tree(v) == before and bool(lines(out))
ALL = [("new", "Projects/Kite", "--text", "hi"), ("set", "Tools", "owner", "Remi"), ("append", "Tools", "more"), ("move", "Projects/Boat", "Archive/Boat"), ("trash", "Old"), ("tidy",)]
check("core", 30, "a dry run touches nothing, for all six commands", lambda: all(untouched(*c) for c in ALL))
for p, name, cmd in [(9, "new", ALL[0]), (6, "set", ALL[1]), (6, "append", ALL[2]), (12, "move", ALL[3]), (10, "trash", ALL[4]), (6, "tidy", ALL[5])]:
    check("extra", p, f"{name}: the real run does exactly what was announced", lambda cmd=cmd: dry(*cmd))
def nothing():
    d, v = world({"A.md": "x\n"})
    with d: before = tree(v); c, out, _ = run(v, "tidy", "--dry-run"); return c == 0 and lines(out) == [] and tree(v) == before
check("extra", 4, "nothing to do means no lines", nothing)
def errors():
    for cmd in [("new", "Tools"), ("append", "Nope", "x"), ("move", "Nope", "B"), ("move", "Old", "Tools"), ("trash", "Nope")]:
        d, v = world()
        with d:
            before = tree(v); c, out, _ = run(v, *cmd, "--dry-run")
            if c == 0 or lines(out) or tree(v) != before: return False
    return True
check("keep", 7, "a command that would fail also fails in a dry run", errors)
def normal():
    d, v = world()
    with d:
        for c in ALL: assert run(v, *c)[0] == 0
        n = json.loads((v / "notes.json").read_text())["writes"]
        return (v / "Archive/Boat.md").read_text() == FILES["Projects/Boat.md"] and (v / "Tools.md").read_text() == "---\nowner: Remi\nupdated: 2026-12-01\n---\nSaw.\nFor [[Archive/Boat]]\nmore\n" and (v / ".trash/Old.md").exists() and (v / "index.md").read_text() == "# Index\n- [[Archive/Boat]]\n- [[Tools]]\n- [[Projects/Kite]]\n" and n["Tools"] == 4 and n["index"] == 3 and n["Archive/Boat"] == 1
check("keep", 6, "real runs still do the same work", normal)
def reading():
    d, v = world()
    with d: return run(v, "list")[1].split() == ["Clean", "Old", "Projects/Boat", "Tools", "index"] and run(v, "show", "Old")[1] == "no links\n"
check("keep", 4, "list and show still work", reading)
