import json
import os
from datetime import date


class Vault:
    def __init__(self, root):
        self.root = root

    def path(self, name):
        return os.path.join(self.root, name + ".md")

    def names(self):
        found = []
        for folder, folders, files in os.walk(self.root):
            folders[:] = sorted(f for f in folders if not f.startswith("."))
            for f in sorted(files):
                if f.endswith(".md"):
                    found.append(os.path.relpath(os.path.join(folder, f), self.root)[:-3])
        return sorted(found)

    def read(self, name):
        try:
            with open(self.path(name), encoding="utf-8", newline="") as f:
                return f.read()
        except FileNotFoundError:
            raise SystemExit(f"no note called {name}")

    def write(self, name, text):
        os.makedirs(os.path.dirname(self.path(name)), exist_ok=True)
        with open(self.path(name), "w", encoding="utf-8", newline="") as f:
            f.write(text)
        self.count(name)

    def count(self, name):
        file = os.path.join(self.root, "notes.json")
        state = {"writes": {}}
        if os.path.exists(file):
            with open(file, encoding="utf-8") as f:
                state = json.load(f)
        state["writes"][name] = state["writes"].get(name, 0) + 1
        with open(file, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=1, sort_keys=True)

    def exists(self, name):
        return os.path.exists(self.path(name))


def today():
    return os.environ.get("NOTES_TODAY") or date.today().isoformat()
