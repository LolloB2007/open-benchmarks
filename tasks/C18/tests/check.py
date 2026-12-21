import os, signal, subprocess, sys, tempfile
from pathlib import Path
from bench import *
# Each worker is a real process. It obeys one command per line and answers when it is done.
WORKER = r'''
import sys, os
sys.path.insert(0, "/app")
from notesearch import Session
state, log, mode = sys.argv[1:4]
class Server:
    def note(self, w):
        fd = os.open(log, os.O_WRONLY | os.O_APPEND | os.O_CREAT); os.write(fd, (w + "\n").encode()); os.close(fd)
    def embed(self, t): self.note("embed"); return [[0.0]] * len(t)
    def unload(self):
        self.note("unload")
        if mode == "fail": raise OSError("server gone")
open_ = []
for line in sys.stdin:
    c = line.strip()
    if c == "in": s = Session(Server(), state); s.__enter__(); open_.append(s)
    elif c == "embed": open_[-1].embed(["x"])
    elif c == "out": open_.pop().__exit__(None, None, None)
    elif c == "raise":
        try:
            with Session(Server(), state) as s: s.embed(["x"]); raise ValueError("x")
        except ValueError: pass
    print("ok", flush=True)
'''
class World:
    def __init__(self, mode="ok"): self.mode = mode; self.d = tempfile.TemporaryDirectory(); self.state = self.d.name + "/state/deep"; self.log = self.d.name + "/log"; self.all = []
    def __enter__(self): return self
    def __exit__(self, *a):
        for p in self.all: p.kill(); p.wait(); p.stdin.close(); p.stdout.close()
        self.d.cleanup()
    def new(self):
        p = subprocess.Popen([sys.executable, "-c", WORKER, self.state, self.log, self.mode], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); self.all.append(p); return p
    def do(self, p, *cs):
        for c in cs:
            p.stdin.write(c + "\n"); p.stdin.flush()
            if p.stdout.readline().strip() != "ok": raise RuntimeError("worker died")
    def unloads(self): return Path(self.log).read_text().split().count("unload") if os.path.exists(self.log) else 0
    def kill(self, p): p.send_signal(signal.SIGKILL); p.wait()
def alarm(*a): raise TimeoutError()
signal.signal(signal.SIGALRM, alarm)
def limited(fn):
    def run():
        signal.alarm(60)
        try: return fn()
        finally: signal.alarm(0)
    return run
def two():
    with World() as w:
        a, b = w.new(), w.new(); w.do(a, "in", "embed"); w.do(b, "in", "embed"); w.do(a, "out"); first = w.unloads(); w.do(b, "embed", "out"); return first == 0 and w.unloads() == 1
check("core", 35, "stays loaded while another process uses it", limited(two))
def alone():
    with World() as w:
        a = w.new(); w.do(a, "in", "embed", "out"); one = w.unloads(); w.do(a, "in", "embed", "out"); return one == 1 and w.unloads() == 2
check("keep", 15, "the last one unloads it, every time", limited(alone))
def killed():
    with World() as w:
        a, b = w.new(), w.new(); w.do(a, "in", "embed"); w.do(b, "in", "embed"); w.kill(a); w.do(b, "out"); return w.unloads() == 1
check("keep", 20, "a killed process doesn't keep it loaded for ever", limited(killed))
def killed_before():
    with World() as w:
        a = w.new(); w.do(a, "in", "embed"); w.kill(a); b, c = w.new(), w.new(); w.do(b, "in"); w.do(c, "in"); w.do(b, "out"); z = w.unloads(); w.do(c, "out"); return z == 0 and w.unloads() == 1
check("extra", 8, "after a crash, counting is right again", limited(killed_before))
def many():
    with World() as w:
        ps = [w.new() for _ in range(5)]
        for p in ps: w.do(p, "in")
        for p in ps[:4]: w.do(p, "out")
        z = w.unloads(); late = w.new(); w.do(late, "in"); w.do(ps[4], "out"); y = w.unloads(); w.do(late, "out"); return z == 0 and y == 0 and w.unloads() == 1
check("extra", 8, "many processes, coming and going", limited(many))
def nested():
    with World() as w:
        a = w.new(); w.do(a, "in", "in", "embed", "out"); z = w.unloads(); w.do(a, "embed", "out"); return z == 0 and w.unloads() == 1
check("extra", 7, "two sessions inside one process", limited(nested))
def fails():
    with World("fail") as w:
        a = w.new(); w.do(a, "in", "embed", "out"); w.do(a, "in", "out"); return w.unloads() == 2
check("keep", 4, "a failed unload doesn't break the command", limited(fails))
def error():
    with World() as w:
        a, b = w.new(), w.new(); w.do(b, "in"); w.do(a, "raise"); z = w.unloads(); w.do(b, "out"); return z == 0 and w.unloads() == 1
check("extra", 3, "an error inside the block releases it too", limited(error))
