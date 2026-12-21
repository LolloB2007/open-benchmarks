cd /app && python3 - <<'E'
p="store.py"; s=open(p).read()
a=s.index("    def path(self, name):"); b=s.index("def today():")
s=s[:a].replace("        self.root = root\n","        self.root = root\n        self.changes = {}  # file -> new content, or None if deleted; nothing is written before commit()\n")+'''    def path(self, name):
        return os.path.join(self.root, name + ".md")

    def names(self):
        found = set()
        for folder, folders, files in os.walk(self.root):
            folders[:] = sorted(f for f in folders if not f.startswith("."))
            found.update(os.path.join(folder, f) for f in files if f.endswith(".md"))
        for file, text in self.changes.items():
            hidden = any(part.startswith(".") for part in os.path.relpath(file, self.root).split(os.sep))
            if text is None:
                found.discard(file)
            elif file.endswith(".md") and not hidden:
                found.add(file)
        return sorted(os.path.relpath(f, self.root)[:-3] for f in found)

    def load(self, file):
        if file in self.changes:
            return self.changes[file]
        if not os.path.exists(file):
            return None
        with open(file, encoding="utf-8", newline="") as f:
            return f.read()

    def read(self, name):
        text = self.load(self.path(name))
        if text is None:
            raise SystemExit(f"no note called {name}")
        return text

    def write(self, name, text):
        self.changes[self.path(name)] = text
        self.count(name)

    def remove(self, name):
        self.changes[self.path(name)] = None

    def count(self, name):
        file = os.path.join(self.root, "notes.json")
        state = json.loads(self.load(file) or '{"writes": {}}')
        state["writes"][name] = state["writes"].get(name, 0) + 1
        self.changes[file] = json.dumps(state, indent=1, sort_keys=True)

    def exists(self, name):
        return self.load(self.path(name)) is not None

    def commit(self, dry_run=False):
        """Prints every file that changes and, unless it is a dry run, changes it."""
        for file, text in sorted(self.changes.items()):
            there = os.path.exists(file)
            if text is None:
                if there:
                    print("delete", os.path.relpath(file, self.root))
                    if not dry_run:
                        os.remove(file)
                continue
            if there:
                with open(file, encoding="utf-8", newline="") as f:
                    if f.read() == text:
                        continue
            print("change" if there else "create", os.path.relpath(file, self.root))
            if not dry_run:
                os.makedirs(os.path.dirname(file), exist_ok=True)
                with open(file, "w", encoding="utf-8", newline="") as f:
                    f.write(text)


'''+s[b:]
open(p,"w").write(s)
p="notes.py"; s=open(p).read()
s=s.replace("    os.remove(vault.path(args.name))\n","    vault.remove(args.name)\n")
s=s.replace('''    vault.read(args.name)
    target = os.path.join(vault.root, ".trash", args.name + ".md")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    os.replace(vault.path(args.name), target)
''','''    vault.changes[os.path.join(vault.root, ".trash", args.name + ".md")] = vault.read(args.name)
    vault.remove(args.name)
''')
s=s.replace('''    def command(title, run, *names):
        c = commands.add_parser(title)
''','''    def command(title, run, *names, writes=True):
        c = commands.add_parser(title)
        if writes:
            c.add_argument("--dry-run", action="store_true", help="show what would change, without touching anything")
''')
s=s.replace('"\\n".join(vault.names())))','"\\n".join(vault.names())), writes=False)').replace('end=""), "name")','end=""), "name", writes=False)')
s=s.replace("    args.run(Vault(args.vault), args)","    vault = Vault(args.vault)\n    args.run(vault, args)\n    vault.commit(getattr(args, \"dry_run\", False))")
open(p,"w").write(s)
E
