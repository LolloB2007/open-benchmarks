import json
from pathlib import Path

from .screen import ScreenError
from .sender import send


class Outbox:
    def __init__(self, path, screen):
        self.path = Path(path)
        self.screen = screen

    def items(self):
        return json.loads(self.path.read_text()) if self.path.exists() else []

    def _save(self, items):
        self.path.write_text(json.dumps(items, indent=2, ensure_ascii=False))

    def add(self, contact, text):
        self._save(self.items() + [{"contact": contact, "text": text, "status": "waiting"}])

    def run(self):
        items = self.items()
        for item in items:
            if item["status"] == "sent":
                continue
            try:
                item["status"] = send(self.screen, item["contact"], item["text"])["status"]
            except ScreenError as error:
                item["status"] = "failed"
                item["error"] = str(error)
            self._save(items)
        return items
