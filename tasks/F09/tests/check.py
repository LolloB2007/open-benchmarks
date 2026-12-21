import sys; sys.path.insert(0, "/tests")
from bench import *; from model import *
f, ev, eq, ps = dcf()
try: a = data("result.json")
except Exception: a = {}
check("core", 15, "free cash flows", lambda: len(a["fcf"]) == 5 and all(near(x, y, 0.06) for x, y in zip(a["fcf"], f)))
check("extra", 15, "enterprise value", lambda: near(a["enterprise_value"], ev, 0.5))
check("extra", 10, "equity value", lambda: near(a["equity_value"], eq, 0.5))
check("core", 15, "value per share", lambda: near(a["value_per_share"], ps, 0.05))
for k, v in CASES.items(): check("extra", 5, k, lambda: near(a["sensitivity"][k], dcf(**v)[3], 0.05))
check("extra", 5, "note is 250 words at most", lambda: 0 < words(text("note.md")) <= 250)
