from bench import *
try: a = data("answer.json")
except Exception: a = {}
S = {"aster": (22.46, "does not fit"), "borea": (21.96, "fits"), "dune": (16.36, "fits"), "ember": (32.54, "does not fit")}
get = lambda n: a["setups"][n]
for n, (gb, v) in S.items():
    check("extra", 5, f"{n}: memory", lambda: near(get(n)["memory_gb"], gb, 0.02) or (n == "ember" and near(get(n)["memory_gb"], 29.02, 0.02)))
check("core", 20, "verdicts right for aster, borea, dune and ember", lambda: all(get(n)["verdict"] == v for n, (_, v) in S.items()))
check("core", 10, "cirrus is unknown, not guessed", lambda: get("cirrus")["verdict"] == "unknown" and get("cirrus")["memory_gb"] is None)
K = dict(c1="theoretical", c2="verified", c3="unsupported", c4="theoretical", c5="unsupported", c6="unsupported", c7="verified", c8="theoretical")
for c, v in K.items(): check("extra", 3, f"claim {c}", lambda: a["claims"][c] == v)
check("extra", 1, "answer.md is under 300 words", lambda: 0 < words(text("answer.md")) < 300)
