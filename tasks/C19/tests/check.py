import subprocess, sys, tempfile
from bench import *
def run(files, *args):
    with tempfile.TemporaryDirectory() as d:
        v = Path(d) / "v"
        for name, body in files.items():
            p = v / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(body.encode())
        r = subprocess.run([sys.executable, str(APP / "vault.py"), "--vault", str(v), "rename", *args], cwd=APP, capture_output=True, text=True, timeout=20)
        return r.returncode, {p.relative_to(v).as_posix(): p.read_bytes().decode() for p in v.rglob("*") if p.is_file()}
def after(body, old="Boat log", new="Sea diary", extra=None, where="Other.md"):
    code, files = run({"Boat log.md": "# Boat\n", where: body, **(extra or {})}, old, new)
    assert code == 0 and "Sea diary.md" in "".join(files); return files[where]
def same(*pairs): return all(after(a) == b for a, b in pairs)
check("core", 25, "quoted links in the properties", lambda: same(
    ('---\nproject: "[[Boat log]]"\nstatus: active\n---\nText\n', '---\nproject: "[[Sea diary]]"\nstatus: active\n---\nText\n'),
    ('---\nrelated:\n  - "[[Boat log]]"\n  - "[[Engine]]"\ntags: [a, b]\n---\n', '---\nrelated:\n  - "[[Sea diary]]"\n  - "[[Engine]]"\ntags: [a, b]\n---\n'),
    ("---\nup: '[[Boat log|the log]]'\n---\n", "---\nup: '[[Sea diary|the log]]'\n---\n")))
check("core", 15, "links with a display text", lambda: same(("a [[Boat log|the log]] b [[Boat log]]\n", "a [[Sea diary|the log]] b [[Sea diary]]\n")))
check("extra", 10, "headings and embeds", lambda: same(("[[Boat log#June]] ![[Boat log#June|x]] ![[Boat log]]\n", "[[Sea diary#June]] ![[Sea diary#June|x]] ![[Sea diary]]\n")))
check("extra", 8, "upper and lower case", lambda: same(("[[boat LOG]] and [[BOAT log|Boat log]]\n", "[[Sea diary]] and [[Sea diary|Boat log]]\n")))
def relative():
    _, f = run({"Area/Boat log.md": "x\n", "Area/B.md": "[l](Boat%20log.md)\n", "Other/C.md": "[l](../Area/Boat%20log.md#June) [x](../Area/Boat%20log%202.md)\n", "D.md": "[l](Area/Boat%20log.md)\n"}, "Boat log", "Sea diary")
    return f["Area/B.md"] == "[l](Sea%20diary.md)\n" and f["Other/C.md"] == "[l](../Area/Sea%20diary.md#June) [x](../Area/Boat%20log%202.md)\n" and f["D.md"] == "[l](Area/Sea%20diary.md)\n"
check("extra", 12, "Markdown links with relative paths", relative)
def twins():
    files = {"Boat log.md": "top\n", "Old/Boat log.md": "old\n", "Links.md": "[[Boat log]] [[Old/Boat log]] [[Old/Boat log|o]] [t](Boat%20log.md) [o](Old/Boat%20log.md)\n"}
    _, f = run(files, "Old/Boat log", "Sea diary")
    return f["Links.md"] in [f"[[Boat log]] [[{n}]] [[{n}|o]] [t](Boat%20log.md) [o](Old/Sea%20diary.md)\n" for n in ("Old/Sea diary", "Sea diary")] and "Old/Sea diary.md" in f and f["Boat log.md"] == "top\n"
check("extra", 12, "two notes with the same name", twins)
check("extra", 6, "the renamed note's links to itself", lambda: run({"Boat log.md": "see [[Boat log#June]]\n"}, "Boat log", "Sea diary")[1] == {"Sea diary.md": "see [[Sea diary#June]]\n"})
def other():
    body = "[[Boat log 2]] [[My Boat log]] Boat log `[[Boat log]]`\r\n\n```\n[[Boat log]]\n```\n[w](https://example.org/Boat%20log.md)\ttail  \n"
    return after(body) == body
check("keep", 7, "similar names, code, plain text and line endings stay", other)
check("extra", 5, "new names with special characters", lambda: after("[[Boat log|a]]\n", new=r"Sea diary") == "[[Sea diary|a]]\n" and run({"A (1).md": "x", "B.md": "[[A (1)|q]] [k](A%20(1).md)"}, "A (1)", r"R\1 & D")[1].get("B.md", "").startswith("[[R\\1 & D|q]]"))
