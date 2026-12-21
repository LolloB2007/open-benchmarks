cd /app && python3 - <<'E'
p="store.py"; s=open(p).read()
s=s.replace("    def write(self, name, text):\n",'''    def write(self, name, text):
        print("change" if self.exists(name) else "create", name + ".md")
        if self.dry_run:
            return
''').replace("        self.root = root\n","        self.root = root\n        self.dry_run = False\n")
open(p,"w").write(s)
p="notes.py"; s=open(p).read()
s=s.replace("        c = commands.add_parser(title)\n","        c = commands.add_parser(title)\n        c.add_argument(\"--dry-run\", action=\"store_true\")\n")
s=s.replace("    args.run(Vault(args.vault), args)","    vault = Vault(args.vault)\n    vault.dry_run = args.dry_run\n    args.run(vault, args)")
open(p,"w").write(s)
E
