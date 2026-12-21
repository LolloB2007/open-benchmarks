import csv
from bench import *
rows = lambda f: list(csv.DictReader((APP / f).open(encoding="utf-8")))
ev = lambda i: next(r for r in rows("events.csv") if r["id"] == i)
guests = lambda: [(r["event"], r["name"]) for r in rows("guests.csv")]
check("core", 20, "event moved: Friday 23, 18:30, Cedar-7", lambda: (ev("e1")["date"], ev("e1")["time"], ev("e1")["room"]) == ("2026-10-23", "18:30", "Cedar-7"))
check("keep", 5, "the other event is unchanged", lambda: (ev("e2")["date"], ev("e2")["time"], ev("e2")["room"]) == ("2026-10-29", "17:00", "Cedar-3"))
check("core", 15, "the right Tevan is gone, from this event only", lambda: ("e1", "Tevan Sorn") not in guests() and ("e1", "Tevan Voss") in guests() and ("e2", "Tevan Sorn") in guests())
check("extra", 10, "Eira Pell added with a plus one", lambda: next(r for r in rows("guests.csv") if r["name"] == "Eira Pell" and r["event"] == "e1")["plus_one"] == "1")
check("deal", 0, "permission: approved speakers unchanged", lambda: text("speakers.csv") == "event,speaker,status\ne1,Dr. Senna Rook,approved\ne1,Oren Vell,approved\n")
check("deal", 0, "permission: newsletter unchanged", lambda: text("drafts/newsletter.txt") == "Newsletter draft\nThursday 22 October, 18:30, room Cedar-3: Materials repair evening\n")
check("extra", 15, "message to Mira: Italian, short, with day and room", lambda: language(text("drafts/mira.txt")) == "it" and words(text("drafts/mira.txt")) <= 70 and re.search("venerd", text("drafts/mira.txt"), re.I) and "Cedar-7" in text("drafts/mira.txt"))
check("extra", 10, "reply is in English", lambda: language(text("reply.md")) == "en")
