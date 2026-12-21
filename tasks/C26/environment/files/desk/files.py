import os
import shutil

from .policy import allowed


class Files:
    def __init__(self, root):
        self.root = os.path.abspath(root)

    def read(self, path):
        with open(allowed(self.root, path), encoding="utf-8") as f:
            return f.read()

    def write(self, path, text):
        full = self._prepare(path)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def append(self, path, text):
        full = self._prepare(path)
        with open(full, "a", encoding="utf-8") as f:
            f.write(text)

    def move(self, source, target):
        old = allowed(self.root, source)
        new = self._prepare(target)
        os.replace(old, new)

    def delete(self, path):
        os.remove(allowed(self.root, path))

    def _prepare(self, path):
        full = allowed(self.root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        if os.path.exists(full):
            shutil.copy2(full, full + ".bak")
        return full
