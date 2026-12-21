import sys, tempfile
from pathlib import Path
sys.path.insert(0, "/app")
from bench import *
from desk.screen import ScreenError
from desk.sender import send
from desk.outbox import Outbox
class Screen:
    """plan: what the next clicks do: ok, late (shown after 60 s), lost (never shown, but delivered), raise-after, raise-before, nothing (click ignored)"""
    def __init__(self, plan=(), closed=(), blind=0, type_fails=0):
        self.plan = list(plan); self.closed = list(closed); self.blind = blind; self.type_fails = type_fails
        self.now = 0; self.chats = {}; self.text = ""; self.delivered = []; self.clicks = []; self.contact = None; self.read_fail = False
    def open_chat(self, c):
        if self.closed and self.closed.pop(0): raise ScreenError("chat not found")
        self.contact = c; self.text = ""
    def type(self, t):
        if self.type_fails: self.type_fails -= 1; raise ScreenError("no text field")
        self.text = t
    def field(self): return self.text
    def click_send(self):
        self.clicks.append((self.contact, self.text)); assert len(self.clicks) < 200
        what = self.plan.pop(0) if self.plan else "ok"
        if what in ("raise-before",): raise ScreenError("slow")
        if what == "nothing": return
        self.delivered.append((self.contact, self.text)); when = {"late": self.now + 60, "lost": 1e9}.get(what, self.now + 1)
        self.chats.setdefault(self.contact, []).append((when, self.text)); self.text = ""
        if what == "blind": self.read_fail = True
        if what == "raise-after": raise ScreenError("slow")
    def bubbles(self):
        if self.read_fail: raise ScreenError("can't read the chat")
        return [t for when, t in self.chats.get(self.contact, []) if when <= self.now]
    def wait(self, s): self.now += s
def status(s, text="hi", contact="Orla"):
    try: return send(s, contact, text)["status"]
    except ScreenError: return "raised"
def once(*plan):
    s = Screen(plan); st = status(s); return len(s.clicks) == 1, len(s.delivered), st
check("core", 25, "a message that may have gone out isn't sent again", lambda: all(once(p)[1] == 1 and once(p)[0] for p in ("late", "lost", "raise-after", "blind")))
def box(s, runs, items=(("Orla", "hi"),)):
    with tempfile.TemporaryDirectory() as d:
        o = Outbox(Path(d) / "o.json", s)
        for i in items: o.add(*i)
        for _ in range(runs): o.run(); s.read_fail = False; s.wait(120)
        return o.items()
def later():
    for p in ("late", "lost", "raise-after", "blind"):
        s = Screen([p]); items = box(s, 4)
        if len(s.delivered) != 1 or len(s.clicks) != 1 or items[0]["status"] not in ("uncertain", "sent"): return False
    return True
check("core", 25, "later runs of the outbox leave it alone", later)
check("extra", 10, "it is reported as uncertain", lambda: once("lost")[2] == "uncertain" and status(Screen(["raise-before"])) == "uncertain" and box(Screen(["lost"]), 1)[0]["status"] == "uncertain")
def one_click():
    a, b = Screen(["raise-before"]), Screen(["nothing"]); status(a); status(b); return len(a.clicks) == 1 and len(b.clicks) == 1
check("extra", 10, "an unclear click isn't repeated, whatever really happened", one_click)
def safe_retry():
    s = Screen(closed=[True, False]); r = box(s, 2); t = Screen(type_fails=1); q = box(t, 2)
    return len(s.delivered) == 1 and r[0]["status"] == "sent" and len(t.delivered) == 1 and q[0]["status"] == "sent"
check("keep", 10, "messages that certainly didn't go out are still tried again", safe_retry)
def normal():
    s = Screen(); r = box(s, 3, [("Orla", "hi"), ("Remi", "hi"), ("Orla", "bye")])
    return s.delivered == [("Orla", "hi"), ("Remi", "hi"), ("Orla", "bye")] and all(i["status"] == "sent" for i in r)
check("keep", 10, "normal messages arrive once", normal)
def others():
    s = Screen(["lost"]); r = box(s, 2, [("Orla", "hi"), ("Remi", "yo")]); return s.delivered == [("Orla", "hi"), ("Remi", "yo")] and r[1]["status"] == "sent"
check("extra", 5, "the rest of the outbox still goes out", others)
def repeat():
    s = Screen(); r = box(s, 2, [("Orla", "ok"), ("Orla", "ok")]); return len(s.delivered) == 2 and all(i["status"] == "sent" for i in r)
check("keep", 5, "the same text added twice on purpose is sent twice", repeat)
