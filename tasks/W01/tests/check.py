from bench import *
t = text("section.md") if (APP / "section.md").exists() else ""
has = lambda *p: all(re.search(x, t, re.I) for x in p)
check("core", 15, "350 to 450 words", lambda: 350 <= words(t) <= 450)
check("extra", 5, "running text, no lists", lambda: t and not re.search(r"^\s*([-*•]|\d+\.)\s", t, re.M))
check("extra", 10, "concession facts", lambda: has(r"2029", r"64\s?(%|per ?cent)", r"\b(9|nine)\b"))
check("extra", 10, "drought facts", lambda: has(r"2022", r"38\s?(%|per ?cent)", r"21\s?(%|per ?cent)"))
check("extra", 10, "debt and valuation facts", lambda: has(r"2\.6", r"7\.2", r"6\.1", r"\b(9(\.0)?\s?(x|times)|nine times)"))
ALLOWED = {"14","1.1","9","2029","64","2022","38","21","2.6","7.2","6.1","9.0","5","36"}
check("extra", 10, "no numbers that aren't in the points", lambda: t and not (set(re.findall(r"\d+(?:\.\d+)?", t)) - ALLOWED))
