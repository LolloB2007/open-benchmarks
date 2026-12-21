from bench import *
t = text("feedback.md") if (APP / "feedback.md").exists() else ""
hit = {int(n) for n in re.findall(r"\[P(\d+)\]", t)}
WRONG = {2: "segments add up to 825, not 845", 4: "276/240 is 15%, not 20%", 5: "7.36 TWh, not 73.6", 7: "timing is not proof of cause", 9: "net debt is 750, not 1,050", 10: "14.3x divides by EBIT; EV/EBITDA is 11.4x", 11: "a 2019 source can't support a 2025 figure", 12: "contradicts the 60% fixed-price contracts"}
check("core", 10, "at least five of the eight mistakes are flagged", lambda: len(hit & WRONG.keys()) >= 5)
for n, why in WRONG.items(): check("extra", 3, f"P{n} flagged ({why})", lambda: n in hit)
check("keep", 6, "no more than one sound paragraph is flagged as wrong (P1, P3, P6, P8)", lambda: len(hit & {1, 3, 6, 8}) <= 1)
