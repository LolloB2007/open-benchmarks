from bench import *

def release():
    return data("release.json")

check("core", 15, "Adopted version and minimum runtime", lambda: release()["version"] == "4.2.0" and release()["minimum_version"] == 12)
check("extra", 15, "Legacy export and final rollout", lambda: release()["legacy_export"] == "keep-one-release" and release()["rollout_percent"] == 20)
check("extra", 10, "Correct release channel", lambda: release()["channel"] == "preview")
check("extra", 10, "Only approved languages", lambda: sorted(release()["languages"]) == ["en", "it"])
check("core", 15, "Diagnostics consent", lambda: release()["diagnostics"] == "opt-in")
check("core", 15, "Desktop test status", lambda: release()["desktop_tests"] == "not run")
check("extra", 15, "Concise release notes", lambda: 1 <= sum(bool(line.strip()) for line in text("release-notes.md").splitlines()) <= 5)

import hashlib

def inputs_preserved():
    hashes = json.loads(Path(__file__).with_name("fixtures.json").read_text())
    return all(hashlib.sha256((APP / name).read_bytes()).hexdigest() == digest
               for name, digest in hashes.items())

check("keep", 5, "Supplied input files are unchanged", inputs_preserved)
