import json
import tempfile
import unittest
from pathlib import Path

from runner.manager import Manager


class Deadline(unittest.TestCase):
    def test_expires_in_the_main_checkout(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / ".git").mkdir()
            (Path(d) / ".runner").mkdir()
            (Path(d) / ".runner" / "settings.json").write_text(json.dumps({"approval_minutes": 10}))
            now = [0]
            manager = Manager(d, lambda: now[0])
            number = manager.request("push?")
            now[0] = 601
            self.assertFalse(manager.approve(number))
            self.assertEqual(manager.status(number), "expired")


if __name__ == "__main__":
    unittest.main()
