from bench import *

LIMITS = {"book":22,"cancel":24,"seats":28,"details":26,"waitlist":25}

def interface():
    return data("ui-it.json")

def announcement():
    return text("annuncio.md").casefold()

def proper_interface():
    return set(interface()) == set(LIMITS) and all(isinstance(value, str) and value.strip() for value in interface().values())

def within_limits():
    return proper_interface() and all(len(interface()[key]) <= length for key, length in LIMITS.items())

check("core", 20, "Announcement and all interface keys delivered", lambda: proper_interface() and words(announcement()) >= 28)
check("extra", 15, "Interface character limits", within_limits)
check("extra", 10, "Count placeholder preserved only in the seats field", lambda: interface()["seats"].count("{count}") == 1 and all("{count}" not in value for key, value in interface().items() if key != "seats"))
check("extra", 10, "Required localized terms", lambda: "laboratorio di riparazione" in announcement() and "prenota" in interface()["book"].casefold() and re.search(r"lista d[’']attesa", interface()["waitlist"].casefold()))
check("extra", 15, "Date, hours and minimum age", lambda: "17 maggio 2032" in announcement() and "14:30" in announcement() and "17:00" in announcement() and re.search(r"\b14\s+anni", announcement()))

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
