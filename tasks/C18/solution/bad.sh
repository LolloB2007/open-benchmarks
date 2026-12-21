cd /app && python3 - <<'E'
p="notesearch/session.py"; s=open(p).read()
s=s.replace("        return self\n\n    def embed","        self._count(1)\n        return self\n\n    def _count(self, change):\n        path = os.path.join(self.state_dir, \"users\")\n        n = int(open(path).read()) if os.path.exists(path) else 0\n        with open(path, \"w\") as f:\n            f.write(str(n + change))\n        return n + change\n\n    def embed")
s=s.replace("        try:\n            self.server.unload()","        if self._count(-1) > 0:\n            return False\n        try:\n            self.server.unload()")
open(p,"w").write(s)
E
