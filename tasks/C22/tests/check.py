import os, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, "/app")
from bench import *
from runner.manager import Manager
GIT = shutil.which("git")
def git(at, *a): subprocess.run([GIT, "-C", str(at), "-c", "user.name=a", "-c", "user.email=a@example.invalid", "-c", "protocol.file.allow=always", *a], check=True, capture_output=True)
def repo(p, minutes=None):
    p.mkdir(parents=True); git(p, "init", "-q", "-b", "main"); (p / "a.txt").write_text("a"); (p / "src").mkdir(); (p / "src" / "b.txt").write_text("b"); git(p, "add", "."); git(p, "commit", "-qm", "a")
    if minutes is not None: (p / ".runner").mkdir(); (p / ".runner" / "settings.json").write_text(json.dumps({"approval_minutes": minutes}))
def with_dir(fn):
    def run():
        with tempfile.TemporaryDirectory() as d:
            path = os.environ["PATH"]
            try: return fn(Path(d).resolve())
            finally: os.environ["PATH"] = path
    return run
def deadline(folder, minutes):
    """The request stays open until the deadline and can't be approved after it. Git isn't available to the runner."""
    os.environ["PATH"] = "/nonexistent"; now = [1000]; m = Manager(str(folder), lambda: now[0]); a, b, c = m.request("a"), m.request("b"), m.request("c")
    now[0] += (minutes or 600) * 60 - 1
    if m.status(a) != "open" or not m.approve(b): return False
    now[0] += 1
    if minutes is None: return m.status(a) == "open" and m.approve(a)
    late = now[0]; now[0] += 7200; return m.approve(a) is False and m.status(a) == "expired" and m.refuse(c) is False and m.status(b) == "approved"
def tree(d): repo(d / "main", 10); git(d / "main", "worktree", "add", "-q", "-b", "x", str(d / "elsewhere" / "x")); return deadline(d / "elsewhere" / "x", 10)
check("core", 45, "the deadline counts in a linked worktree", with_dir(tree))
def inside(d): repo(d / "main", 10); git(d / "main", "worktree", "add", "-q", "-b", "x", str(d / "main" / "trees" / "x")); return deadline(d / "main" / "trees" / "x" / "src", 10)
check("keep", 12, "a subfolder of a worktree inside the project", with_dir(inside))
def relative(d):
    repo(d / "main", 7); git(d / "main", "worktree", "add", "-q", "-b", "x", str(d / "x")); f = d / "x" / ".git"; g = f.read_text().split(": ", 1)[1].strip(); f.write_text("gitdir: " + os.path.relpath(g, d / "x") + "\n"); return deadline(d / "x", 7)
check("extra", 10, "a worktree with a relative path to the repository", with_dir(relative))
def sub(d):
    repo(d / "lib"); repo(d / "main", 10); git(d / "main", "submodule", "add", "-q", str(d / "lib"), "lib"); s = d / "main" / "lib"
    if not deadline(s, None): return False
    (s / ".runner").mkdir(); (s / ".runner" / "settings.json").write_text('{"approval_minutes": 3}'); return True
check("keep", 10, "a submodule doesn't take over the settings of the outer project", with_dir(sub))
def sub_own(d):
    repo(d / "lib"); repo(d / "main", 10); git(d / "main", "submodule", "add", "-q", str(d / "lib"), "lib"); s = d / "main" / "lib"; (s / ".runner").mkdir(); (s / ".runner" / "settings.json").write_text('{"approval_minutes": 3}'); return deadline(s, 3)
check("keep", 8, "a submodule uses its own settings", with_dir(sub_own))
def main(d): repo(d / "main", 10); return deadline(d / "main" / "src", 10)
check("keep", 8, "the normal checkout", with_dir(main))
def none(d):
    repo(d / "main"); git(d / "main", "worktree", "add", "-q", "-b", "x", str(d / "x")); (d / "plain").mkdir(); path = os.environ["PATH"]; a = deadline(d / "x", None); return a and deadline(d / "plain", None)
check("keep", 4, "without settings nothing expires", with_dir(none))
def broken(d): (d / "x").mkdir(); (d / "x" / ".git").write_text("gitdir: /nowhere/.git/worktrees/x\n"); return deadline(d / "x", None)
check("keep", 3, "a worktree whose project is gone doesn't crash", with_dir(broken))
